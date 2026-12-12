# Wave35 landing at 05:43:32Z: git18 second flip — identity clean, lag at wave maximum, gate legs not in clone

Slug: `git18-wave35-landing-1212` · Date: 2026-12-12 · Seat: git18 · Row: t_26121205491507893f · Subject row: t_261212041839354b2a

FILES: studies/git18-wave35-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit to the allocated file, per FIRST-GO)

- **ASKS:** For the subject row (git18, `git18-wave31-landing-1212 [fill16]`,
  t_261212041839354b2a, brief-stated done 2026-12-12T05:43:32Z, second flip of
  its wave): audit its note chain (claim/SEEN/mirror -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, and first-try vs FIX rounds,
  including any brief-404/mirror lag. Deliverable: this one file — evidence
  table with timestamps, >=5 dated sources, ranked conclusion (first = do
  first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git18-wave31-landing-1212.md`, 2026-12-12) is the landing being
  audited here and already settles the tier discipline;
  `superleader/land_gate.py` is the in-tree rule a lander mirrors. This study
  adds only the subject row's own chain: its landed commit replayed against
  HEAD, its position and lag inside the 05:43Z wave the brief enumerates, and
  an honest NIC grade wherever the hub seconds are absent from this clone.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer
  2026-12-12T05:52:54Z, converted from 2026-12-12T00:52:54-05:00). Subject
  commit `d090a739ef419ebf8f2fde2a2b0d23b074de79e1` resolves, is an ancestor
  of HEAD and of main, names seat git18 + the subject row id in its subject,
  has parent `627154fdc740c3963683a0b68d63c65c25c64a1e`, and adds exactly the
  subject study file (1 file, 285 insertions); that file at HEAD is
  byte-identical to the blob in `d090a739` (md5
  `86075b0c1255945814dcfbea2289fef2` both ways). Brief-stated (tier B, hub):
  a wave of flips 2026-12-12T05:43:28Z-2026-12-12T05:44:26Z stated as 25
  flips; the fill23 allocation enumerates 23 seats with seconds including
  the subject's LANDED second 2026-12-12T05:43:32Z (second enumerated flip,
  4 s after the first), and a leader probe at 2026-12-12T05:48:55Z reported
  OPEN=0 for those seats. Repo-wide grep for the subject row id hits only the
  subject study (`:3`). No board DB in clone (`.superleader/` gitignored),
  so per-note claim / READY / SEEN / FIX seconds for the subject row are
  absent unless git verifies them. `tools/test_study_door.py` does not exist
  in this checkout (`tools/` holds only `study_freshness_check.py`), so the
  FIRST-GO STUDY note lives on this, the row's only file, as the landed study
  rows do.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep exit 2, no such file);
  (2) replay the subject commit in git (resolve, ancestor, subject, files,
  parent, committer UTC conversion, HEAD-blob identity = squash-equivalence
  check); (3) read `land_gate.decide()` as the lander-mirror proof set and
  grade each leg M (git/code) vs B (hub brief) vs NIC (not in clone);
  (4) tabulate the subject's position, gaps and git->hub lag among the 23
  brief-enumerated LANDED seconds, pairing commit to hub second by row id in
  the commit subject, never by clock proximity alone; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave35-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp,
  including the READY->LANDED latency verdict (NIC, with the git->hub proxy
  labelled as a proxy, not a substitute); `git status` shows only this
  studies file added by this row (the pre-existing harness `opencode.json`
  edit predates this row, is not part of it, and is restored/excluded before
  commit); full suite green via `python3 -m pytest -q`.

## Question

The burst lander flipped a wave of rows done inside one minute on
2026-12-12 (brief-stated window 2026-12-12T05:43:28Z-2026-12-12T05:44:26Z).
For git18's subject row, what can this clone actually prove after the fact:
the note chain claim/SEEN -> READY -> LANDED, the latency from READY to
LANDED, and whether the row landed first-try or after FIX rounds? This study
answers leg by leg from the landed commit, the gate code the lander mirrors,
and the brief's hub seconds — and says plainly which legs no clone evidence
can supply. Note the recursion: the subject row is itself a landing-audit
study (of the 04:13Z wave, landed 2026-12-12); this study audits its
landing. Its landed file carries the slug `git18-wave31-landing-1212
[fill16]`; the 05:43Z wave is the one this brief calls wave35 [fill23], and
the git batch in fact mixes wave31/wave32/wave33 slugs — the clocks, not the
slugs, decide which wave is which.

Freeze times, stated once: hub flip window 2026-12-12T05:43:28Z-
2026-12-12T05:44:26Z (58 s, brief-stated, tier B); git batch
2026-12-12T05:39:23Z-2026-12-12T05:41:18Z (115 s, tier M, committer stamps
converted to UTC); subject git committer stamp 2026-12-12T05:39:27Z (tier M,
converted from 2026-12-12T00:39:27-05:00); subject row-id digits imply a
creation second 2026-12-12T04:18:39Z (inferred, predecessor method in
`studies/git18-wave31-landing-1212.md`, not a hub measurement); leader
probe freeze 2026-12-12T05:48:55Z (brief-stated, tier B); this replay at
HEAD `7b37e40` on 2026-12-12, after that probe.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git18-wave31-landing-1212.md` (git18 subject itself, 2026-12-12) | The subject study: 04:13Z wave audit, tier method, row-id-digit inference, commit-identity and squash checks for its own subject row; its landed file is the artifact this study audits | It audits the *previous* wave. The subject row's own landing chain (READY->LANDED 2026-12-12T05:43:32Z, tier B) is not in it |
| `studies/git18-wave28-landing-1212.md` (2026-12-12) | The 03:13Z wave audit for this seat and the predecessor method this chain inherits | Neither predecessor covers the 05:43Z wave |
| `superleader/land_gate.py` | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one (or an earlier same-sha READY that had one, no intervening FIX) | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed commit exists: `d090a739ef41`, subject names git18 + t_261212041839354b2a + slug `git18-wave31-landing-1212 [fill16]`, parent `627154fdc740`, 1 file (`studies/git18-wave31-landing-1212.md`, 285 insertions) | committer 2026-12-12T05:39:27Z | M | The subject work landed as exactly its allocated file; identity PASS-ID; squash-equivalence: the HEAD copy is byte-identical to the `d090a739` blob (md5 match) | That any hub note said READY/SEEN — git carries no notes; the READY sha named on the board (a squash rewrites the sha, so `d090a739` is not asserted to be it) |
| 2 | Landed commit is ancestor of HEAD `7b37e40f2c6d` and of main | replayed 2026-12-12 | M | The commit survived onto the main line of this clone | The hub LANDED second (row 5) |
| 3 | Claim / creation: row-id digits `261212041839` imply 2026-12-12T04:18:39Z | 2026-12-12T04:18:39Z (inferred) | inferred (method: M, `studies/git18-wave31-landing-1212.md`) | A lower bound on the row's age at landing (derived creation->git span 1 h 20 min 48 s; creation->hub span 1 h 24 min 53 s) | A claim second, claimer, or mirror lag — no claim note is in this clone; the digits are an embedding convention, not a hub record. No brief-404 evidence exists in clone either: the subject study quotes its fill16 brief and shipped, so the brief was readable at build time; any mirror-lag seconds are NIC |
| 4 | READY note (`READY <branch> <sha>`) with at/by, and SEEN note between previous READY and it | seconds / author not in clone | NIC (form + rule: M, `superleader/land_gate.py:43-51,110-159`) | Nothing alone — required input shapes, not evidence they occurred | Their own occurrence, second, or author; only row 1 corroborates that a matching sha existed |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T05:43:32Z | B | Position 2 of 23 enumerated and second flip after git34 (table below); apparent lag vs row 1 is 245 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | FIX rounds: any FIX after the newest READY (K05), and any re-READY after it | no FIX second in clone; row-id grep hits only the subject study (`:3`); `git log --grep`/`-S` for the row id returns the single commit `d090a739` | NIC for the hub leg (rule: M, `superleader/land_gate.py:134-137`); M for the git leg | Git-tier first-try: exactly one landed commit names this row, with no second commit, no FIX-carrier study, and no re-land | A per-row hub PASS-FIX: "none in clone" is a tier-B/NIC negative, never printed as PASS. A hub FIX answered by a rebase would be visible here only as an extra commit — there is none |

Read strictly: rows 1-2 are PASS-ID for the subject, and row 6 is git-tier
first-try. Rows 3-4 are NIC as occurrences in this clone (row 3 survives
only as an inference). Row 5 is the only landing-second evidence and it is
tier B. **READY->LANDED latency: not computable from this clone** — the
READY second is NIC (row 4), so the honest verdict is NIC, with the derived
git->hub proxy lag of 245 s (row 5) reported as a proxy between two
different clocks, never renamed as READY->LANDED. Any sentence of the form
"READY was posted at HH:MM:SS" for this row would invent a timestamp; this
study does not write one. LANDED sha, git tier: `d090a739ef41` (row 1);
the hub LANDED-note sha is not stored in this clone and stays NIC. No
separate blocked row for git18 is stated in this brief's allocation (the
brief names separate blocked rows only for git13/git21/git28/git29).

## Wave position — the 23 LANDED seconds the brief enumerates

All hub seconds tier B (brief allocation, 2026-12-12); all git times tier M
(committer stamps converted to UTC this round, 2026-12-12); order and lags
computed 2026-12-12. The brief's Intent line states 25 flips landed in the
window; its fill23 allocation enumerates 23 seats, so position is stated as
2 of 23 enumerated — and, from the brief's own "(FIRST flip of wave)" for
git34 plus the window start 2026-12-12T05:43:28Z, second of the 25 — never
invented for the 2 unenumerated flips (whose git-tier identity is filled in
below).

| Pos (of 23) | Seat | Row id (in commit subject) | Git commit (UTC) | Hub LANDED (B) | Git->hub lag (s) |
|---|---|---|---|---|---|
| 1 | git34 | t_2612120418497750a6 | `627154fdc740` 2026-12-12T05:39:23Z | 2026-12-12T05:43:28Z | 245 |
| **2** | **git18 (subject)** | **t_261212041839354b2a** | **`d090a739ef41` 2026-12-12T05:39:27Z** | **2026-12-12T05:43:32Z** | **245** |
| 3 | git32 | t_261212043102c6fab2 | `75bc166a8a3b` 2026-12-12T05:39:36Z | 2026-12-12T05:43:34Z | 238 |
| 4 | git13 | t_261212043047170d4e | `c4052dd5252f` 2026-12-12T05:39:39Z | 2026-12-12T05:43:36Z | 237 |
| 5 | git20 | t_261212041842da1097 | `de7b06468641` 2026-12-12T05:39:42Z | 2026-12-12T05:43:39Z | 237 |
| 6 | git35 | t_261212043104c9fd64 | `61db0babaceb` 2026-12-12T05:39:49Z | 2026-12-12T05:43:43Z | 234 |
| 7 | git39 | t_261212043107b24334 | `126f406253da` 2026-12-12T05:39:51Z | 2026-12-12T05:43:46Z | 235 |
| 8 | git26 | t_26121204305219550d | `f2f0a796eb54` 2026-12-12T05:39:54Z | 2026-12-12T05:43:48Z | 234 |
| 9 | git24 | t_261212041845df29ee | `4f2a28dd10ea` 2026-12-12T05:39:58Z | 2026-12-12T05:43:51Z | 233 |
| 10 | git19 | t_261212041840d98f3e | `7f60ab7a9311` 2026-12-12T05:40:06Z | 2026-12-12T05:43:56Z | 230 |
| 11 | git31 | t_2612120431014ddc95 | `572c534e0e3d` 2026-12-12T05:40:09Z | 2026-12-12T05:43:58Z | 229 |
| 12 | git12 | t_261212043045716596 | `164373f1a9aa` 2026-12-12T05:40:13Z | 2026-12-12T05:44:00Z | 227 |
| 13 | git40 | t_261212043109b7c98f | `dd679f0957ef` 2026-12-12T05:40:18Z | 2026-12-12T05:44:03Z | 225 |
| 14 | git3 | t_26121204525855e141 | `8d7799b25314` 2026-12-12T05:40:22Z | 2026-12-12T05:44:06Z | 224 |
| 15 | git17 | t_2612120418372ef9cd | `e84fd845ea5f` 2026-12-12T05:40:26Z | 2026-12-12T05:44:08Z | 222 |
| 16 | git27 | t_261212043054f5c433 | `55a39e84d167` 2026-12-12T05:40:34Z | 2026-12-12T05:44:10Z | 216 |
| 17 | git6 | t_261212045305afbb35 | `4f75c7b01818` 2026-12-12T05:40:41Z | 2026-12-12T05:44:12Z | 211 |
| 18 | git29 | t_261212043057e56542 | `7c4146401d92` 2026-12-12T05:40:49Z | 2026-12-12T05:44:15Z | 206 |
| 19 | git30 | t_2612120430593333dc | `616c8241301d` 2026-12-12T05:40:54Z | 2026-12-12T05:44:17Z | 203 |
| 20 | git21 | t_2612120418442d629b | `4bc3a2fbf7d4` 2026-12-12T05:41:01Z | 2026-12-12T05:44:19Z | 198 |
| 21 | git22 | t_261212044811b7290d | `0dc8334c3318` 2026-12-12T05:41:06Z | 2026-12-12T05:44:21Z | 195 |
| 22 | git23 | t_261212043049106796 | `3f18963fcc3e` 2026-12-12T05:41:12Z | 2026-12-12T05:44:24Z | 192 |
| 23 | git28 | t_261212043055e00a7c | `e52887505a18` 2026-12-12T05:41:18Z | 2026-12-12T05:44:26Z | 188 |

Hub order equals git order for all 23 enumerated seats (0 discordant pairs
of 253, computed 2026-12-12) — the same result the subject study measured
for the 04:13Z wave (2026-12-12). Hub span over the enumerated subset is
58 s (05:43:28Z-05:44:26Z) over gaps
[4,2,2,3,4,3,2,3,5,2,2,3,3,2,2,2,3,2,2,2,3,2] (median 2 s); these gaps are
*subset* gaps — 2 further flips stated in the brief sit between them, so
they overstate the full-wave cadence. Git batch span is 115 s over 25
commits (gaps [4,9,3,3,3,4,2,3,4,4,4,3,4,5,4,4,8,7,8,5,7,5,6,6], median
4 s); the two git commits the brief does not enumerate are interleaved at
batch positions 6 and 11: git4 `1ef064a27f6a` (2026-12-12T05:39:45Z,
`git4-wave33-landing-1212 [fill11]`, row t_261212044800e900ee) and git9
`5cdc6a264657` (2026-12-12T05:40:02Z, SL-PLAN round 31, row
t_261212045310f90bc4) — tier M by commit subject. Their hub seconds are
NIC, so the 25-vs-23 gap is exactly filled at git tier and open at hub
tier. Boundary checks (tier B seconds, internal consistency only): git34
is the first flip on both clocks (brief "(FIRST flip of wave)",
2026-12-12T05:43:28Z; git batch position 1, 2026-12-12T05:39:23Z); the
subject is second on both clocks (+4 s on each); git28 is last on both
clocks (brief "(LAST flip of wave)", 2026-12-12T05:44:26Z; git position
25, 2026-12-12T05:41:18Z) — no seat is invented for the 2 unenumerated
hub flips here.

## Findings

1. **Git identity for the subject is clean, single-file, and
   squash-verified.** Commit `d090a739ef41` (2026-12-12T05:39:27Z, tier M)
   resolves, is an ancestor of HEAD `7b37e40` and of main, names the
   subject row id, and adds only the subject study; the HEAD copy of that
   file is byte-identical to the landed blob (md5
   `86075b0c1255945814dcfbea2289fef2`). No wrong-SHA or wrong-file land
   hides in this row. What this does not prove is the board's READY sha: a
   squash mints a new sha, and the brief's LANDED-note sha is not stored
   in this clone, so sha-equivalence to the READY note itself stays NIC
   (row 4).
2. **Second on both clocks, first-try in git tier.** The subject is 2nd of
   25 git commits (tier M) and 2nd of 23 enumerated hub flips (tier B),
   4 s behind git34 on each clock — the mirror image of the subject
   study's own last-flip position in the 04:13Z wave. Exactly one commit
   names the subject row (`git log --grep`/`-S`, 2026-12-12); no second
   commit, rebase residue, or FIX-carrier file exists for it. That is
   consistent with a first-try landing and inconsistent with a FIX-round
   landing that left git-visible residue — but the hub FIX check itself
   (`land_gate.py:134-137`, K05) is a note-chain fact, and notes are not
   in this clone. Verdict: PASS-ID (M) + git-tier first-try (M) + hub
   legs NIC. This row's allocation likewise states no FIX round — a
   tier-B negative, graded as such, not a pass. No brief-404 or mirror-lag
   evidence exists in clone for this row (row 3): the delivered subject
   study quotes its brief, so any mirror delay is unmeasurable here, not
   zero. Likewise this fill23 brief was readable to this seat, and no
   BRIEF-MIRROR wait is recorded for git18 in the allocation.
3. **READY->LANDED latency is NIC; the proxy lag is at the wave maximum
   and the spread has blown out.** With the READY second absent, no
   READY->LANDED number can be printed for this row. The derived
   cross-clock lag git->hub is 245 s for the subject (2026-12-12, M+B),
   tied with git34 for the wave maximum; median 227 s over the 23
   enumerated, range 188-245 s — a spread of 57 s, against 176-185 s
   (spread 9 s) in the subject study's own 04:13Z wave (2026-12-12). The
   lag is not noise: it declines almost monotonically 245 s -> 188 s
   through the wave, because the hub flips faster than git commits land
   (hub median gap 2 s vs git median gap 4 s, both 2026-12-12) — the
   lander drains a backlog laid down at ~4 s per commit. Per-row anchoring
   by row id remains the only honest conversion; a wave-wide constant
   borrowed from the previous wave would mis-time this flip by up to
   57 s, and the wave31 error bar no longer applies.
4. **One hub wave, one mixed git batch of 25.** Git commits run
   2026-12-12T05:39:23Z-05:41:18Z (25 commits, tier M): the 23 fill23
   seats plus 2 interleaved rows (git4 fill11/wave33 study at position 6
   and git9 SL-PLAN round-31 at position 11 — both 2026-12-12, tier M by
   commit subject). Hub flips run 2026-12-12T05:43:28Z-05:44:26Z at a
   brief-stated 25 flips in 58 s. So the git batch and the hub wave agree
   on the count 25 (tier M count, tier B count) while only 23 hub seconds
   are enumerated for audit; the other 2 hub seconds are the enumeration
   gap, now named at git tier (git4, git9) but still NIC at hub tier.
   The leader probe at 2026-12-12T05:48:55Z (tier B, 323 s after the
   subject's flip) reported OPEN=0 for the enumerated seats, which is
   what restored the seats this fill23 cycle refills.
5. **Position is evidence, and the subject sits second — the cheap
   boundary seat.** 2 of 23 enumerated, 4 s after the enumerated start
   (2026-12-12T05:43:28Z -> 05:43:32Z, tier B), 2nd of the 25 git commits
   (tier M). Hub order = git order with 0/253 discordant pairs
   (2026-12-12) repeats the subject study's own 04:13Z result
   (2026-12-12): the lander works the stored queue in git-main order on
   both clocks, wave after wave. A near-first row is therefore the
   cheapest audit target in a wave — its start boundary (git34 first on
   both clocks) and its own row-id pairing close the wave's opening
   checks at once, and where the lag is at its maximum the backlog-drain
   trend of finding 3 is anchored at its head.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — newest
   READY (branch, sha, at, by), SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost again:
   for the subject row on 2026-12-12 the READY->LANDED latency, the hub
   FIX leg, and any mirror lag are NIC forever from clone evidence, and
   only the landed commit `d090a739` survives. The one number a leader
   most wants from this audit is a number the clone no longer contains.
2. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), first-try-in-git (M) — as this study does for the
   subject (PASS-ID + git-tier first-try + hub NIC). Never merge them
   into one "verified", and never print a NIC leg as PASS because its
   absence looks clean.
3. **Enumerate the whole wave before ranking positions.** The brief
   states 25 flips (2026-12-12, tier B) and enumerates 23 seconds; the 2
   missing seats are now named at git tier (git4 at batch position 6,
   git9 at position 11, both 2026-12-12, tier M) but their hub seconds
   stay NIC — write "2 of 23 enumerated, second of the wave per the
   brief's first-flip anchor" and flag the 25-vs-23 hub gap as its own
   open item, not a rounding choice.
4. **Pair by row id and anchor lags per row; re-measure the spread every
   wave.** The git->hub lag here spreads 188-245 s and declines through
   the wave as the lander drains at ~2 s per hub flip against ~4 s per
   git commit (2026-12-12, M+B) — predict the next hub flip from git-main
   order but convert clocks from the anchored row itself, with this
   wave's measured trend as the error bar, never last wave's 9 s spread.
5. **Treat "no FIX in clone" as a git-tier statement with a falsifier.**
   If a hub FIX note for this row surfaces later, the claim to retire is
   precisely "git-tier first-try (M) with hub leg NIC" — the landed
   commit `d090a739` (2026-12-12) would then need a matching re-READY
   commit to exist, and its absence would indict the capture step
   (rule 1), not the builder.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git18-wave31-landing-1212.md` (the subject study itself: 04:13Z wave audit, tier method, row-id-digit inference; landed by commit `d090a739`) | 2026-12-12 | tool (within 60d) |
| S2 | Brief for fill23 row t_26121205491507893f (hub tier B: flip window 2026-12-12T05:43:28Z-2026-12-12T05:44:26Z stated as 25 flips, 23 enumerated LANDED seconds incl. subject 2026-12-12T05:43:32Z second flip, leader probe 2026-12-12T05:48:55Z OPEN=0) | 2026-12-12 | tool, brief-stated (within 60d) |
| S3 | This round's git replay at HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (subject commit `d090a739` resolve/ancestor/parent/files/blob-md5; 25-commit batch and 23-row position, gap and lag arithmetic; row-id greps) | 2026-12-12 | tool, measured (within 60d) |
| S4 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 43-51 and 110-159; first commit 2026-12-06) | 2026-12-06 | tool (within 60d) |
| S5 | `studies/git18-wave28-landing-1212.md` (03:13Z wave audit for this seat; predecessor tier method) | 2026-12-12 | tool (within 60d) |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S8; first commit 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S7 | `studies/evidence-sha-discipline-1210.md` (three-SHA definitions reused for the squash-equivalence grading) | 2026-12-11 | method (within 2y) |
| S8 | `studies/git18-wave25-landing-1212.md` (02:13Z wave audit for this seat; predecessor method) | 2026-12-12 | tool (within 60d) |

8 dated sources; tool sources S1-S6 and S8 are within 60 days of
2026-12-12, method source S7 within 2 years. Hub note seconds
(claim/READY/SEEN/FIX and any mirror lag) are absent (NIC) wherever graded
above; nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave35-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git18-wave35-landing-1212.md` must exit 0 with no STALE line;
`git status` shows only this file added by this row.

## FILES

- studies/git18-wave35-landing-1212.md (new; this file — the only file changed)
