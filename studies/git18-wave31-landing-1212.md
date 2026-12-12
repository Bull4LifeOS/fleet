# Wave-31 landing at 04:13:10Z: git18 last flip — identity clean, tightest lag yet, gate legs not in clone

Slug: `git18-wave31-landing-1212` · Date: 2026-12-12 · Seat: git18 · Row: t_261212041839354b2a · Subject row: t_2612120316298fdd4e

FILES: studies/git18-wave31-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit to the allocated file, per FIRST-GO)

- **ASKS:** For the subject row (git18, `git18-wave28-landing-1212 [fill15]`,
  t_2612120316298fdd4e, brief-stated done 2026-12-12T04:13:10Z, last flip of
  its wave): audit its note chain (claim/SEEN/mirror -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, and first-try vs FIX rounds,
  including any brief-404/mirror lag. Deliverable: this one file — evidence
  table with timestamps, >=5 dated sources, ranked conclusion (first = do
  first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git18-wave28-landing-1212.md`, 2026-12-12) is the landing being
  audited here and already settles the tier discipline;
  `superleader/land_gate.py` is the in-tree rule a lander mirrors. This study
  adds only the subject row's own chain: its landed commit replayed against
  HEAD, its position and lag inside the 04:12Z wave the brief enumerates, and
  an honest NIC grade wherever the hub seconds are absent from this clone.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer
  2026-12-12T04:53:05Z, converted from 2026-12-11T23:53:05-05:00). Subject
  commit `ff871c1fc235e9a41210915e4606ff47565aaee5` resolves, is an ancestor
  of HEAD and of main, names seat git18 + the subject row id in its subject,
  has parent `b7871b562f69eb3373fb9bfa0c7c0d3900c7fa5f`, and adds exactly the
  subject study file (1 file, 257 insertions); that file at HEAD is
  byte-identical to the blob in `ff871c1` (md5
  `6e682cb0e113ab3fa81c3043598378da` both ways). Brief-stated (tier B, hub):
  a wave of flips 2026-12-12T04:12:13Z-2026-12-12T04:13:10Z stated as 25
  flips; the fill16 allocation enumerates 16 seats with seconds including
  the subject's LANDED second 2026-12-12T04:13:10Z (stated last flip of the
  wave), and a leader probe at 2026-12-12T04:18:25Z reported OPEN=0 for
  those seats. Repo-wide grep for the subject row id hits only the subject
  study (`:3`, `:240`). No board DB in clone (`.superleader/` gitignored),
  so per-note claim / READY / SEEN / FIX seconds for the subject row are
  absent unless git verifies them.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep exit 2, no such file);
  (2) replay the subject commit in git (resolve, ancestor, subject, files,
  parent, committer UTC conversion, HEAD-blob identity = squash-equivalence
  check); (3) read `land_gate.decide()` as the lander-mirror proof set and
  grade each leg M (git/code) vs B (hub brief) vs NIC (not in clone);
  (4) tabulate the subject's position, gaps and git->hub lag among the 16
  brief-enumerated LANDED seconds, pairing commit to hub second by row id in
  the commit subject, never by clock proximity alone; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave31-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp,
  including the READY->LANDED latency verdict (NIC, with the git->hub proxy
  labelled as a proxy, not a substitute); `git status` shows only this
  studies file added by this row (the pre-existing harness `opencode.json`
  edit predates this row, is restored before commit, and is not part of
  it); full suite green via `python3 -m pytest -q`.

## Question

The burst lander flipped a wave of rows done inside one minute on
2026-12-12 (brief-stated window 2026-12-12T04:12:13Z-2026-12-12T04:13:10Z).
For git18's subject row, what can this clone actually prove after the fact:
the note chain claim/SEEN -> READY -> LANDED, the latency from READY to
LANDED, and whether the row landed first-try or after FIX rounds? This study
answers leg by leg from the landed commit, the gate code the lander mirrors,
and the brief's hub seconds — and says plainly which legs no clone evidence
can supply. Note the recursion: the subject row is itself a landing-audit
study (of the 03:13Z wave); this study audits its landing. Its landed file
carries the older slug `git18-wave28-landing-1212 [fill15]`; the 04:12Z wave
is the one this brief calls wave31 [fill16] — the clocks, not the slugs,
decide which wave is which.

Freeze times, stated once: hub flip window 2026-12-12T04:12:13Z-
2026-12-12T04:13:10Z (57 s, brief-stated, tier B); git batch
2026-12-12T04:09:16Z-2026-12-12T04:10:09Z (53 s, tier M, committer stamps
converted to UTC); subject git committer stamp 2026-12-12T04:10:09Z (tier M,
converted from 2026-12-11T23:10:09-05:00); subject row-id digits imply a
creation second 2026-12-12T03:16:29Z (inferred, predecessor method in
`studies/git18-wave28-landing-1212.md`, not a hub measurement); leader
probe freeze 2026-12-12T04:18:25Z (brief-stated, tier B); this replay at
HEAD `f4ea304` on 2026-12-12, after that probe.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git18-wave28-landing-1212.md` (git18 subject itself, 2026-12-12) | The subject study: 03:13Z wave audit, tier method, row-id-digit inference, commit-identity and squash checks for its own subject row | It audits the *previous* wave. The subject row's own landing chain (READY->LANDED 2026-12-12T04:13:10Z, tier B) is not in it |
| `studies/git18-wave25-landing-1212.md` (2026-12-12) | The 02:13Z wave audit for this seat and the predecessor method this chain inherits | Neither predecessor covers the 04:12Z wave |
| `studies/git8-wave30-landing-1212.md` (2026-12-12) | Same tier method on the adjacent wave: both-clocks stamping and per-row anchoring ranked first | Same method, different seat, different wave (04:12Z); this study applies it to git18 as the last flip |
| `superleader/land_gate.py` | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one (or an earlier same-sha READY that had one, no intervening FIX) | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed commit exists: `ff871c1fc235`, subject names git18 + t_2612120316298fdd4e + slug `git18-wave28-landing-1212 [fill15]`, parent `b7871b562f69`, 1 file (`studies/git18-wave28-landing-1212.md`, 257 insertions) | committer 2026-12-12T04:10:09Z | M | The subject work landed as exactly its allocated file; identity PASS-ID; squash-equivalence: the HEAD copy is byte-identical to the `ff871c1` blob (md5 match) | That any hub note said READY/SEEN — git carries no notes; the READY sha named on the board (a squash rewrites the sha, so `ff871c1` is not asserted to be it) |
| 2 | Landed commit is ancestor of HEAD `f4ea304727ec` and of main | replayed 2026-12-12 | M | The commit survived onto the main line of this clone | The hub LANDED second (row 5) |
| 3 | Claim / creation: row-id digits `261212031629` imply 2026-12-12T03:16:29Z | 2026-12-12T03:16:29Z (inferred) | inferred (method: M, `studies/git18-wave28-landing-1212.md`) | A lower bound on the row's age at landing (derived creation->git span 53 min 40 s; creation->hub span 56 min 41 s) | A claim second, claimer, or mirror lag — no claim note is in this clone; the digits are an embedding convention, not a hub record. No brief-404 evidence exists in clone either: the subject study quotes its fill15 brief (its S9) and shipped, so the brief was readable at build time; any mirror-lag seconds are NIC |
| 4 | READY note (`READY <branch> <sha>`) with at/by, and SEEN note between previous READY and it | seconds / author not in clone | NIC (form + rule: M, `superleader/land_gate.py:43-51,110-159`) | Nothing alone — required input shapes, not evidence they occurred | Their own occurrence, second, or author; only row 1 corroborates that a matching sha existed |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T04:13:10Z | B | Position 16 of 16 enumerated and the stated last flip of the 25-flip wave (table below); apparent lag vs row 1 is 181 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | FIX rounds: any FIX after the newest READY (K05), and any re-READY after it | no FIX second in clone; row-id grep hits only the subject study (`:3`, `:240`); `git log --grep`/`-S` for the row id returns the single commit `ff871c1` | NIC for the hub leg (rule: M, `superleader/land_gate.py:134-137`); M for the git leg | Git-tier first-try: exactly one landed commit names this row, with no second commit, no FIX-carrier study, and no re-land | A per-row hub PASS-FIX: "none in clone" is a tier-B/NIC negative, never printed as PASS. A hub FIX answered by a rebase would be visible here only as an extra commit — there is none |

Read strictly: rows 1-2 are PASS-ID for the subject, and row 6 is git-tier
first-try. Rows 3-4 are NIC as occurrences in this clone (row 3 survives
only as an inference). Row 5 is the only landing-second evidence and it is
tier B. **READY->LANDED latency: not computable from this clone** — the
READY second is NIC (row 4), so the honest verdict is NIC, with the derived
git->hub proxy lag of 181 s (row 5) reported as a proxy between two
different clocks, never renamed as READY->LANDED. Any sentence of the form
"READY was posted at HH:MM:SS" for this row would invent a timestamp; this
study does not write one. LANDED sha, git tier: `ff871c1fc235` (row 1);
the hub LANDED-note sha is not stored in this clone and stays NIC.

## Wave position — the 16 LANDED seconds the brief enumerates

All hub seconds tier B (brief allocation, 2026-12-12); all git times tier M
(committer stamps converted to UTC this round, 2026-12-12); order and lags
computed 2026-12-12. The brief's Intent line states 25 flips in the window;
its fill16 allocation enumerates 16 seats, so position is stated as 16 of
16 enumerated — and, from the brief's own "(last flip of wave)" plus the
window end 2026-12-12T04:13:10Z, last of the 25 — never invented for the 9
unenumerated flips.

| Pos (of 16) | Seat | Row id (in commit subject) | Git commit (UTC) | Hub LANDED (B) | Git->hub lag (s) |
|---|---|---|---|---|---|
| 1 | git14 | t_26121203234852174b | `c791499fb637` 2026-12-12T04:09:25Z | 2026-12-12T04:12:21Z | 176 |
| 2 | git20 | t_2612120316324ccca0 | `e846c8247b60` 2026-12-12T04:09:32Z | 2026-12-12T04:12:30Z | 178 |
| 3 | git34 | t_261212034102fb292a | `15d78e21bc66` 2026-12-12T04:09:34Z | 2026-12-12T04:12:33Z | 179 |
| 4 | git48 | t_2612120316440d40dc | `430e4977917c` 2026-12-12T04:09:37Z | 2026-12-12T04:12:37Z | 180 |
| 5 | git33 | t_2612120341005446b2 | `72e3292738f0` 2026-12-12T04:09:39Z | 2026-12-12T04:12:39Z | 180 |
| 6 | git37 | t_26121203410792791c | `86de7de745dd` 2026-12-12T04:09:41Z | 2026-12-12T04:12:42Z | 181 |
| 7 | git47 | t_26121203164200e071 | `ff037d60a4f9` 2026-12-12T04:09:44Z | 2026-12-12T04:12:49Z | 185 |
| 8 | git17 | t_26121203162774fb28 | `00167a07e33a` 2026-12-12T04:09:46Z | 2026-12-12T04:12:51Z | 185 |
| 9 | git16 | t_261212031626348346 | `194600737ae4` 2026-12-12T04:09:57Z | 2026-12-12T04:12:54Z | 177 |
| 10 | git21 | t_26121203404310a391 | `78ee31141c00` 2026-12-12T04:09:59Z | 2026-12-12T04:12:56Z | 177 |
| 11 | git41 | t_261212031634ee3ff2 | `214a91acf272` 2026-12-12T04:10:01Z | 2026-12-12T04:12:58Z | 177 |
| 12 | git19 | t_26121203163107c298 | `fc4cd6ff7f6b` 2026-12-12T04:10:03Z | 2026-12-12T04:13:01Z | 178 |
| 13 | git42 | t_261212031635f6e19f | `e706201a062f` 2026-12-12T04:10:04Z | 2026-12-12T04:13:03Z | 179 |
| 14 | git24 | t_261212034048465dde | `0d00abf41c50` 2026-12-12T04:10:06Z | 2026-12-12T04:13:05Z | 179 |
| 15 | git36 | t_2612120341050eb580 | `b7871b562f69` 2026-12-12T04:10:08Z | 2026-12-12T04:13:08Z | 180 |
| **16** | **git18 (subject)** | **t_2612120316298fdd4e** | **`ff871c1fc235` 2026-12-12T04:10:09Z** | **2026-12-12T04:13:10Z** | **181** |

Hub order equals git order for all 16 enumerated seats (0 discordant pairs
of 120, computed 2026-12-12) — the same result the subject study measured
for the 03:13Z wave (2026-12-12). Hub span over the enumerated subset is
49 s (04:12:21Z-04:13:10Z) over gaps [9,3,4,2,3,7,2,3,2,2,3,2,2,3,2]
(median 3 s); these gaps are *subset* gaps — 9 further flips stated in the
brief sit between them, so they overstate the full-wave cadence. Git batch
span is 53 s over 25 commits (gaps [2,2,3,2,2,1,2,2,2,2,1,2,2,1,2,2,11,2,
2,2,1,2,2,1], median 2 s), subject 25th and last (+53 s after batch start;
the 11 s gap before git16 at position 18 is the batch's only pause over
3 s, and it carries the lag step of finding 3 — lags before it climb
176-185 s, after it reset to 177-181 s). Boundary checks (tier B seconds,
internal consistency only): git14 is the first enumerated flip
(2026-12-12T04:12:21Z); the subject is the last enumerated and the brief's
stated window end (2026-12-12T04:13:10Z, "last flip of wave"), consistent
with the 25th of 25 git commits — no seat is invented for the 9
unenumerated flips here.

## Findings

1. **Git identity for the subject is clean, single-file, and
   squash-verified.** Commit `ff871c1fc235` (2026-12-12T04:10:09Z, tier M)
   resolves, is an ancestor of HEAD `f4ea304` and of main, names the
   subject row id, and adds only the subject study; the HEAD copy of that
   file is byte-identical to the landed blob (md5
   `6e682cb0e113ab3fa81c3043598378da`). No wrong-SHA or wrong-file land
   hides in this row. What this does not prove is the board's READY sha: a
   squash mints a new sha, and the brief's LANDED-note sha is not stored
   in this clone, so sha-equivalence to the READY note itself stays NIC
   (row 4).
2. **Last on both clocks, first-try in git tier.** The subject is 25th of
   25 git commits (tier M) and 16th of 16 enumerated hub flips, at the
   brief's window end (tier B) — the only seat whose two "last" claims
   corroborate each other. Exactly one commit names the subject row
   (`git log --grep`/`-S`, 2026-12-12); no second commit, rebase residue,
   or FIX-carrier file exists for it. That is consistent with a first-try
   landing and inconsistent with a FIX-round landing that left git-visible
   residue — but the hub FIX check itself (`land_gate.py:134-137`, K05) is
   a note-chain fact, and notes are not in this clone. Verdict: PASS-ID
   (M) + git-tier first-try (M) + hub legs NIC. The subject's own audit
   (2026-12-12) records no FIX round for *its* subject row either; this
   row's allocation likewise states none — a tier-B negative, graded as
   such, not a pass. No brief-404 or mirror-lag evidence exists in clone
   for this row (row 3): the delivered subject study quotes its brief, so
   any mirror delay is unmeasurable here, not zero.
3. **READY->LANDED latency is NIC; the proxy lag is the tightest measured
   for this seat.** With the READY second absent, no READY->LANDED number
   can be printed for this row. The derived cross-clock lag git->hub is
   181 s for the subject (2026-12-12, M+B), median 179 s over the 16
   enumerated, range 176-185 s — a spread of only 9 s, against 201-234 s
   (spread 33 s, median 212 s) in the subject study's own 03:13Z wave
   (2026-12-12). One wave-wide constant would now mis-time a flip by at
   most 9 s, but the spread is not noise: it climbs 176->185 s, then steps
   down 185->177 s exactly at the batch's one 11 s git pause (before
   git16), then re-climbs to the subject's 181 s. Per-row anchoring by row
   id remains the only honest conversion; the tighter spread earns a
   smaller error bar, not a constant.
4. **One hub wave, one mixed git batch of 25.** Git commits run
   2026-12-12T04:09:16Z-04:10:09Z (25 commits, tier M): the 16 fill16
   seats plus 9 interleaved rows (SL-F/SL-E/SL-X rows, SL-PLAN round-30
   rows, and fill2/fill5/fill24b studies — all 2026-12-12, tier M by
   commit subject). Hub flips run 2026-12-12T04:12:13Z-04:13:10Z at a
   brief-stated 25 flips in 57 s. So the git batch and the hub wave agree
   on the count 25 (tier M count, tier B count) while only 16 hub seconds
   are enumerated for audit; the other 9 hub seconds are the enumeration
   gap, not missing flips. The leader probe at 2026-12-12T04:18:25Z
   (tier B, 315 s after the subject's flip) reported OPEN=0 for the
   enumerated seats, which is what restored the seats this fill16 cycle
   refills.
5. **Position is evidence, and the subject sits last — on purpose-shaped
   order.** 16 of 16 enumerated, 49 s after the enumerated start
   (2026-12-12T04:12:21Z -> 04:13:10Z, tier B), 25th of the 25 git commits
   (tier M). Hub order = git order with 0/120 discordant pairs
   (2026-12-12) repeats the subject study's own 03:13Z result
   (2026-12-12) and the 02:13Z result before it: the lander works the
   stored queue in git-main order on both clocks, wave after wave. A
   last-flip row is therefore the cheapest audit target in a wave — its
   git and hub boundary checks close from both ends at once.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — newest
   READY (branch, sha, at, by), SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost again:
   for the subject row on 2026-12-12 the READY->LANDED latency, the hub
   FIX leg, and any mirror lag are NIC forever from clone evidence, and
   only the landed commit `ff871c1` survives. The one number a leader
   most wants from this audit is a number the clone no longer contains.
2. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), first-try-in-git (M) — as this study does for the
   subject (PASS-ID + git-tier first-try + hub NIC). Never merge them
   into one "verified", and never print a NIC leg as PASS because its
   absence looks clean.
3. **Enumerate the whole wave before ranking positions.** The brief
   states 25 flips (2026-12-12, tier B) and enumerates 16 seconds; until
   the other 9 seats and seconds are named, write "16 of 16 enumerated,
   last of the wave per the brief" — and flag the 25-vs-16 gap as its own
   open item, not a rounding choice.
4. **Pair by row id and anchor lags per row, even when the spread
   shrinks.** The git->hub lag here spreads only 176-185 s (2026-12-12,
   M+B), but with a real step down at the batch's one 11 s pause; predict
   the next hub flip from git-main order (~2 s per git commit in this
   batch, tier M) but convert clocks from the anchored row itself, with
   the wave's measured spread as the error bar.
5. **Treat "no FIX in clone" as a git-tier statement with a falsifier.**
   If a hub FIX note for this row surfaces later, the claim to retire is
   precisely "git-tier first-try (M) with hub leg NIC" — the landed
   commit `ff871c1` (2026-12-12) would then need a matching re-READY
   commit to exist, and its absence would indict the capture step
   (rule 1), not the builder.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git18-wave28-landing-1212.md` (the subject study itself: 03:13Z wave audit, tier method, row-id-digit inference; landed by commit `ff871c1`) | 2026-12-12 | tool (within 60d) |
| S2 | Brief for fill16 row t_261212041839354b2a (hub tier B: flip window 2026-12-12T04:12:13Z-2026-12-12T04:13:10Z stated as 25 flips, 16 enumerated LANDED seconds incl. subject 2026-12-12T04:13:10Z last flip, leader probe 2026-12-12T04:18:25Z OPEN=0) | 2026-12-12 | tool, brief-stated (within 60d) |
| S3 | This round's git replay at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (subject commit `ff871c1` resolve/ancestor/parent/files/blob-md5; 25-commit batch and 16-row position, gap and lag arithmetic; row-id greps) | 2026-12-12 | tool, measured (within 60d) |
| S4 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 43-51 and 110-159; first commit 2026-12-06) | 2026-12-06 | tool (within 60d) |
| S5 | `studies/git8-wave30-landing-1212.md` (adjacent wave: stamp both clocks + READY per landed row ranked first) | 2026-12-12 | tool (within 60d) |
| S6 | `studies/git18-wave25-landing-1212.md` (02:13Z wave audit for this seat; predecessor method) | 2026-12-12 | tool (within 60d) |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S9; first commit 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S8 | `studies/lander-flip-order-0126-1212.md` (01:26Z wave: lander worked git-main order, hub seconds NIC in clone) | 2026-12-12 | tool (within 60d) |
| S9 | `studies/evidence-sha-discipline-1210.md` (three-SHA definitions reused for the squash-equivalence grading) | 2026-12-11 | method (within 2y) |

9 dated sources; tool sources S1-S8 are within 60 days of 2026-12-12,
method source S9 within 2 years. Hub note seconds (claim/READY/SEEN/FIX
and any mirror lag) are absent (NIC) wherever graded above; nothing
hub-side was re-measured in this clone, and no number above rests on an
invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave31-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git18-wave31-landing-1212.md` must exit 0 with no STALE line;
`git status` shows only this file added by this row.

## FILES

- studies/git18-wave31-landing-1212.md (new; this file — the only file changed)
