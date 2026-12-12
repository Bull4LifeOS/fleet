# Wave38 landing at 06:29:24Z: git18 second flip again — clean contiguous 21, lag spread widens to 102 s, gate legs not in clone

Slug: `git18-wave38-landing-1212` · Date: 2026-12-12 · Seat: git18 · Row: t_261212064755c97068 · Subject row: t_26121205491507893f

FILES: studies/git18-wave38-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit to the allocated file, per FIRST-GO)

- **ASKS:** For the subject row (git18, `git18-wave35-landing-1212 [fill23]`,
  t_26121205491507893f, brief-stated done 2026-12-12T06:29:24Z, second flip of
  its wave): audit its note chain (claim/SEEN/mirror -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, and first-try vs FIX rounds,
  including any brief-404/mirror lag. Deliverable: this one file — evidence
  table with timestamps, >=5 dated sources, ranked conclusion (first = do
  first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git18-wave35-landing-1212.md`, 2026-12-12) is the landing being
  audited here and already settles the tier discipline;
  `superleader/land_gate.py` is the in-tree rule a lander mirrors. This study
  adds only the subject row's own chain: its landed commit replayed against
  HEAD, its position and lag inside the 06:29Z wave the brief enumerates, and
  an honest NIC grade wherever the hub seconds are absent from this clone.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (committer
  2026-12-12T06:53:20Z, converted from 2026-12-12T01:53:20-05:00). Subject
  commit `3d096327cf9c802282b0e481306b91ad69bc7def` resolves, is an ancestor
  of HEAD and of main, names seat git18 + the subject row id in its subject,
  has parent `8a57cfb35e2f886017bc644d554c257b99bdbf12`, and adds exactly the
  subject study file (1 file, 309 insertions); that file at HEAD is
  byte-identical to the blob in `3d096327` (md5
  `eaaf17d663364bbaaad3ec2e1a29653e` both ways). Brief-stated (tier B, hub):
  a wave of flips 2026-12-12T06:29:22Z-2026-12-12T06:30:23Z stated as 21
  flips; the fill21c allocation enumerates all 21 seats with seconds including
  the subject's LANDED second 2026-12-12T06:29:24Z (second enumerated flip,
  2 s after the first), and a leader probe at 2026-12-12T06:47:42Z reported
  OPEN=0 for those seats. Repo-wide grep for the subject row id hits only the
  subject study (`:3`, `:286` there). No board DB in clone (`.superleader/`
  gitignored), so per-note claim / READY / SEEN / FIX seconds for the subject
  row are absent unless git verifies them. `tools/test_study_door.py` does not
  exist in this checkout (`tools/` holds `study_freshness_check.py`), so the
  FIRST-GO STUDY note lives on this, the row's only file, as the landed study
  rows do.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: no such file); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC conversion, HEAD-blob identity = squash-equivalence check); (3) read
  `land_gate.decide()` as the lander-mirror proof set and grade each leg M
  (git/code) vs B (hub brief) vs NIC (not in clone); (4) tabulate the
  subject's position, gaps and git->hub lag among the 21 brief-enumerated
  LANDED seconds, pairing commit to hub second by row id in the commit
  subject, never by clock proximity alone; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave38-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp,
  including the READY->LANDED latency verdict (NIC, with the git->hub proxy
  labelled as a proxy, not a substitute); `git status` shows only this
  studies file added by this row (the pre-existing harness `opencode.json`
  edit predates this row, is not part of it, and is restored/excluded before
  commit); full suite green via `python3 -m pytest -q`.

## Question

The burst lander flipped a wave of rows done inside one minute on
2026-12-12 (brief-stated window 2026-12-12T06:29:22Z-2026-12-12T06:30:23Z).
For git18's subject row, what can this clone actually prove after the fact:
the note chain claim/SEEN -> READY -> LANDED, the latency from READY to
LANDED, and whether the row landed first-try or after FIX rounds? This study
answers leg by leg from the landed commit, the gate code the lander mirrors,
and the brief's hub seconds — and says plainly which legs no clone evidence
can supply. Note the recursion: the subject row is itself a landing-audit
study (of the 05:43Z wave, landed 2026-12-12); this study audits its
landing. Its landed file carries the slug `git18-wave35-landing-1212
[fill23]`; the 06:29Z wave is the one this brief calls wave38 [fill21c], and
the git batch in fact mixes wave34/wave35 slugs — the clocks, not the
slugs, decide which wave is which.

Freeze times, stated once: hub flip window 2026-12-12T06:29:22Z-
2026-12-12T06:30:23Z (61 s, brief-stated, tier B); git batch
2026-12-12T06:24:38Z-2026-12-12T06:27:21Z (163 s, tier M, committer stamps
converted to UTC); subject git committer stamp 2026-12-12T06:24:42Z (tier M,
converted from 2026-12-12T01:24:42-05:00); subject row-id digits imply a
creation second 2026-12-12T05:49:15Z (inferred, predecessor method in
`studies/git18-wave35-landing-1212.md`, not a hub measurement); leader
probe freeze 2026-12-12T06:47:42Z (brief-stated, tier B); this replay at
HEAD `406e282` on 2026-12-12, after that probe.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git18-wave35-landing-1212.md` (git18 subject itself, 2026-12-12) | The subject study: 05:43Z wave audit, tier method, row-id-digit inference, commit-identity and squash checks for its own subject row; its landed file is the artifact this study audits | It audits the *previous* wave. The subject row's own landing chain (READY->LANDED 2026-12-12T06:29:24Z, tier B) is not in it |
| `studies/git18-wave31-landing-1212.md` (2026-12-12) | The 04:13Z wave audit for this seat and the predecessor method this chain inherits | Neither predecessor covers the 06:29Z wave |
| `superleader/land_gate.py` | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one (or an earlier same-sha READY that had one, no intervening FIX) | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed commit exists: `3d096327cf9c`, subject names git18 + t_26121205491507893f + slug `git18-wave35-landing-1212 [fill23]`, parent `8a57cfb35e2f`, 1 file (`studies/git18-wave35-landing-1212.md`, 309 insertions) | committer 2026-12-12T06:24:42Z | M | The subject work landed as exactly its allocated file; identity PASS-ID; squash-equivalence: the HEAD copy is byte-identical to the `3d096327` blob (md5 match) | That any hub note said READY/SEEN — git carries no notes; the READY sha named on the board (a squash rewrites the sha, so `3d096327` is not asserted to be it) |
| 2 | Landed commit is ancestor of HEAD `406e28280acd` and of main | replayed 2026-12-12 | M | The commit survived onto the main line of this clone | The hub LANDED second (row 5) |
| 3 | Claim / creation: row-id digits `261212054915` imply 2026-12-12T05:49:15Z | 2026-12-12T05:49:15Z (inferred) | inferred (method: M, `studies/git18-wave35-landing-1212.md`) | A lower bound on the row's age at landing (derived creation->git span 35 min 27 s; creation->hub span 40 min 09 s) | A claim second, claimer, or mirror lag — no claim note is in this clone; the digits are an embedding convention, not a hub record. No brief-404 evidence exists in clone either: the subject study quotes its fill23 brief and shipped, so the brief was readable at build time; any mirror-lag seconds are NIC |
| 4 | READY note (`READY <branch> <sha>`) with at/by, and SEEN note between previous READY and it | seconds / author not in clone | NIC (form + rule: M, `superleader/land_gate.py:43-51,110-159`) | Nothing alone — required input shapes, not evidence they occurred | Their own occurrence, second, or author; only row 1 corroborates that a matching sha existed |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T06:29:24Z | B | Position 2 of 21 enumerated and second flip after git24 (table below); apparent lag vs row 1 is 282 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | FIX rounds: any FIX after the newest READY (K05), and any re-READY after it | no FIX second in clone; row-id grep hits only the subject study; `git log --grep`/`-S` for the row id returns the single commit `3d096327` | NIC for the hub leg (rule: M, `superleader/land_gate.py:134-137`); M for the git leg | Git-tier first-try: exactly one landed commit names this row, with no second commit, no FIX-carrier study, and no re-land | A per-row hub PASS-FIX: "none in clone" is a tier-B/NIC negative, never printed as PASS. A hub FIX answered by a rebase would be visible here only as an extra commit — there is none |

Read strictly: rows 1-2 are PASS-ID for the subject, and row 6 is git-tier
first-try. Rows 3-4 are NIC as occurrences in this clone (row 3 survives
only as an inference). Row 5 is the only landing-second evidence and it is
tier B. **READY->LANDED latency: not computable from this clone** — the
READY second is NIC (row 4), so the honest verdict is NIC, with the derived
git->hub proxy lag of 282 s (row 5) reported as a proxy between two
different clocks, never renamed as READY->LANDED. Any sentence of the form
"READY was posted at HH:MM:SS" for this row would invent a timestamp; this
study does not write one. LANDED sha, git tier: `3d096327cf9c` (row 1);
the hub LANDED-note sha is not stored in this clone and stays NIC. No
separate blocked row for git18 is stated in this brief's allocation (the
brief names separate blocked rows only for git21/git29/git41).

## Wave position — the 21 LANDED seconds the brief enumerates

All hub seconds tier B (brief allocation, 2026-12-12); all git times tier M
(committer stamps converted to UTC this round, 2026-12-12); order and lags
computed 2026-12-12. The brief's Intent line states 21 flips landed in the
window 2026-12-12T06:29:22Z-2026-12-12T06:30:23Z, and its fill21c allocation
enumerates all 21 seats with seconds — so position is stated as 2 of 21
enumerated, with no unenumerated gap this wave. Git batch span is 163 s.

| Pos (of 21) | Seat | Row id (in commit subject) | Git commit (UTC) | Hub LANDED (B) | Git->hub lag (s) |
|---|---|---|---|---|---|
| 1 | git24 | t_26121205492559b054 | `8a57cfb35e2f` 2026-12-12T06:24:38Z | 2026-12-12T06:29:22Z | 284 |
| **2** | **git18 (subject)** | **t_26121205491507893f** | **`3d096327cf9c` 2026-12-12T06:24:42Z** | **2026-12-12T06:29:24Z** | **282** |
| 3 | git38 | t_26121205211374c3ed | `dd541743f9ef` 2026-12-12T06:24:50Z | 2026-12-12T06:29:27Z | 277 |
| 4 | git21 | t_2612120549205a0bf6 | `b0d29177a0f1` 2026-12-12T06:24:59Z | 2026-12-12T06:29:29Z | 270 |
| 5 | git27 | t_2612120549306893b9 | `d76f22abc885` 2026-12-12T06:25:10Z | 2026-12-12T06:29:32Z | 262 |
| 6 | git35 | t_26121205494265e245 | `399f508bb125` 2026-12-12T06:25:15Z | 2026-12-12T06:29:35Z | 260 |
| 7 | git31 | t_261212054937248079 | `144e7b7de584` 2026-12-12T06:25:27Z | 2026-12-12T06:29:37Z | 250 |
| 8 | git29 | t_261212054934f3dbc2 | `6655a05dd287` 2026-12-12T06:25:35Z | 2026-12-12T06:29:41Z | 246 |
| 9 | git30 | t_2612120549352223b6 | `8c88275df1c5` 2026-12-12T06:25:44Z | 2026-12-12T06:29:43Z | 239 |
| 10 | git47 | t_2612120521251a5872 | `b89baef37e0f` 2026-12-12T06:25:50Z | 2026-12-12T06:29:46Z | 236 |
| 11 | git41 | t_2612120521155bb0d6 | `7a3ba4908724` 2026-12-12T06:25:55Z | 2026-12-12T06:29:50Z | 235 |
| 12 | git48 | t_2612120521279bdfbd | `924e5ad63056` 2026-12-12T06:26:01Z | 2026-12-12T06:29:52Z | 231 |
| 13 | git49 | t_261212052128134594 | `45865badda6e` 2026-12-12T06:26:09Z | 2026-12-12T06:29:57Z | 228 |
| 14 | git43 | t_261212052118cf7e6c | `29be340429c3` 2026-12-12T06:26:13Z | 2026-12-12T06:30:01Z | 228 |
| 15 | git45 | t_26121205212245949b | `97d7b8354881` 2026-12-12T06:26:22Z | 2026-12-12T06:30:05Z | 223 |
| 16 | git44 | t_261212052120cf9b6e | `e2dd1ff6125b` 2026-12-12T06:26:28Z | 2026-12-12T06:30:08Z | 220 |
| 17 | git46 | t_2612120521236e8736 | `085d5c1ba786` 2026-12-12T06:26:34Z | 2026-12-12T06:30:12Z | 218 |
| 18 | git50 | t_261212052130502363 | `bcaef9f85af5` 2026-12-12T06:26:39Z | 2026-12-12T06:30:15Z | 216 |
| 19 | git42 | t_261212052117de5310 | `c3fe99be71cc` 2026-12-12T06:26:54Z | 2026-12-12T06:30:18Z | 204 |
| 20 | git3 | t_261212054905446b27 | `e6349b8397b4` 2026-12-12T06:27:09Z | 2026-12-12T06:30:20Z | 191 |
| 21 | git6 | t_2612120549078f2d47 | `3ac874c776f5` 2026-12-12T06:27:21Z | 2026-12-12T06:30:23Z | 182 |

Hub order equals git order for all 21 enumerated seats (0 discordant pairs
of 210, computed 2026-12-12) — the same result the subject study measured
for the 05:43Z wave (2026-12-12) and its predecessor for the 04:13Z wave
(2026-12-12). Hub span over the enumerated set is 61 s
(06:29:22Z-06:30:23Z) over gaps [2,3,2,3,3,2,4,2,3,4,2,5,4,4,3,4,3,3,2,3]
(median 3 s). Git batch span is 163 s over 21 commits (gaps
[4,8,9,11,5,12,8,9,6,5,6,8,4,9,6,6,5,15,15,12], median 8 s); unlike the
05:43Z wave there are no interleaved extra commits — the 21 commits form
one contiguous ancestry range `8a57cfb35e2f^..3ac874c776f5` (count 21,
tier M), mixing 10 wave35 slugs [fill23] with 11 wave34 slugs [fill16b].
Boundary checks (tier B seconds, internal consistency only): git24 is the
first flip on both clocks (brief "(FIRST flip counted)",
2026-12-12T06:29:22Z; git batch position 1, 2026-12-12T06:24:38Z); the
subject is second on both clocks (+2 s hub, +4 s git); git6 is last on
both clocks (brief "(LAST flip counted)", 2026-12-12T06:30:23Z; git
position 21, 2026-12-12T06:27:21Z) — no seat is invented and none is
missing this wave.

## Findings

1. **Git identity for the subject is clean, single-file, and
   squash-verified.** Commit `3d096327cf9c` (2026-12-12T06:24:42Z, tier M)
   resolves, is an ancestor of HEAD `406e282` and of main, names the
   subject row id, and adds only the subject study; the HEAD copy of that
   file is byte-identical to the landed blob (md5
   `eaaf17d663364bbaaad3ec2e1a29653e`). No wrong-SHA or wrong-file land
   hides in this row. What this does not prove is the board's READY sha: a
   squash mints a new sha, and the brief's LANDED-note sha is not stored
   in this clone, so sha-equivalence to the READY note itself stays NIC
   (row 4).
2. **Second on both clocks, first-try in git tier.** The subject is 2nd of
   21 git commits (tier M) and 2nd of 21 enumerated hub flips (tier B),
   2 s behind git24 on the hub clock and 4 s on the git clock — the same
   near-first position it held in the 05:43Z wave (2026-12-12). Exactly
   one commit names the subject row (`git log --grep`/`-S`, 2026-12-12);
   no second commit, rebase residue, or FIX-carrier file exists for it.
   That is consistent with a first-try landing and inconsistent with a
   FIX-round landing that left git-visible residue — but the hub FIX check
   itself (`land_gate.py:134-137`, K05) is a note-chain fact, and notes
   are not in this clone. Verdict: PASS-ID (M) + git-tier first-try (M) +
   hub legs NIC. This row's allocation likewise states no FIX round — a
   tier-B negative, graded as such, not a pass. No brief-404 or mirror-lag
   evidence exists in clone for this row (row 3): the delivered subject
   study quotes its brief, so any mirror delay is unmeasurable here, not
   zero. Likewise this fill21c brief was readable to this seat, and no
   BRIEF-MIRROR wait is recorded for git18 in the allocation.
3. **READY->LANDED latency is NIC; the proxy lag is near the wave maximum
   and the spread has blown out again.** With the READY second absent, no
   READY->LANDED number can be printed for this row. The derived
   cross-clock lag git->hub is 282 s for the subject (2026-12-12, M+B),
   2 s below git24's wave maximum of 284 s; median 235 s over the 21
   enumerated, range 182-284 s — a spread of 102 s, against 188-245 s
   (spread 57 s) in the subject study's own 05:43Z wave (2026-12-12) and
   176-185 s (spread 9 s) in the 04:13Z wave it audited (2026-12-12). The
   lag is not noise: it declines monotonically (one tie, 228 s/228 s)
   284 s -> 182 s through the wave, because the hub flips faster than git
   commits land (hub median gap 3 s vs git median gap 8 s, both
   2026-12-12) — the lander drains a backlog laid down at ~8 s per commit.
   Per-row anchoring by row id remains the only honest conversion; a
   wave-wide constant borrowed from any previous wave would mis-time this
   flip by up to 102 s, and the wave35 error bar (57 s) no longer applies.
4. **One hub wave, one contiguous git batch of exactly 21.** Git commits
   run 2026-12-12T06:24:38Z-06:27:21Z (21 commits, tier M, one unbroken
   ancestry range, no interleaved rows): 10 wave35-slug seats [fill23]
   plus 11 wave34-slug seats [fill16b] (both 2026-12-12, tier M by commit
   subject). Hub flips run 2026-12-12T06:29:22Z-06:30:23Z at a
   brief-stated 21 flips in 61 s, and all 21 seconds are enumerated — the
   enumeration gap that opened the last two git18 audits (25-vs-23 at
   05:43Z, and its predecessors) is closed this wave on both tiers. The
   leader probe at 2026-12-12T06:47:42Z (tier B, 1098 s after the
   subject's flip, 1039 s after the last flip) reported OPEN=0 for the
   enumerated seats, which is what restored the seats this fill21c cycle
   refills.
5. **Position is evidence, and the subject sits second — the cheap
   boundary seat, again.** 2 of 21 enumerated, 2 s after the wave start
   (2026-12-12T06:29:22Z -> 06:29:24Z, tier B), 2nd of the 21 git commits
   (tier M). Hub order = git order with 0/210 discordant pairs
   (2026-12-12) repeats the subject study's own 05:43Z result
   (2026-12-12) and the 04:13Z result before it (2026-12-12): the lander
   works the stored queue in git-main order on both clocks, wave after
   wave. A near-first row is therefore the cheapest audit target in a
   wave — its start boundary (git24 first on both clocks) and its own
   row-id pairing close the wave's opening checks at once, and where the
   lag is near its maximum the backlog-drain trend of finding 3 is
   anchored at its head.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — newest
   READY (branch, sha, at, by), SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost again:
   for the subject row on 2026-12-12 the READY->LANDED latency, the hub
   FIX leg, and any mirror lag are NIC forever from clone evidence, and
   only the landed commit `3d096327` survives. The one number a leader
   most wants from this audit is a number the clone no longer contains.
2. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), first-try-in-git (M) — as this study does for the
   subject (PASS-ID + git-tier first-try + hub NIC). Never merge them
   into one "verified", and never print a NIC leg as PASS because its
   absence looks clean.
3. **Keep enumerating the whole wave — this wave shows it can close.**
   Brief-stated 21 flips (2026-12-12, tier B) and 21 enumerated seconds,
   matched by 21 contiguous git commits (tier M): write "2 of 21
   enumerated, second of the wave on both clocks" and, when a future wave
   again states more flips than it enumerates, flag the gap as its own
   open item rather than a rounding choice, as the 05:43Z audit had to.
4. **Pair by row id and anchor lags per row; re-measure the spread every
   wave.** The git->hub lag here spreads 182-284 s and declines through
   the wave as the lander drains at ~3 s per hub flip against ~8 s per
   git commit (2026-12-12, M+B) — predict the next hub flip from git-main
   order but convert clocks from the anchored row itself, with this
   wave's measured 102 s spread as the error bar, never last wave's.
5. **Treat "no FIX in clone" as a git-tier statement with a falsifier.**
   If a hub FIX note for this row surfaces later, the claim to retire is
   precisely "git-tier first-try (M) with hub leg NIC" — the landed
   commit `3d096327` (2026-12-12) would then need a matching re-READY
   commit to exist, and its absence would indict the capture step
   (rule 1), not the builder.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git18-wave35-landing-1212.md` (the subject study itself: 05:43Z wave audit, tier method, row-id-digit inference; landed by commit `3d096327`) | 2026-12-12 | tool (within 60d) |
| S2 | Brief for fill21c row t_261212064755c97068 (hub tier B: flip window 2026-12-12T06:29:22Z-2026-12-12T06:30:23Z stated as 21 flips, all 21 enumerated LANDED seconds incl. subject 2026-12-12T06:29:24Z second flip, leader probe 2026-12-12T06:47:42Z OPEN=0) | 2026-12-12 | tool, brief-stated (within 60d) |
| S3 | This round's git replay at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (subject commit `3d096327` resolve/ancestor/parent/files/blob-md5; contiguous 21-commit batch and 21-row position, gap and lag arithmetic; row-id greps) | 2026-12-12 | tool, measured (within 60d) |
| S4 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 43-51 and 110-159; first commit 2026-12-06) | 2026-12-06 | tool (within 60d) |
| S5 | `studies/git18-wave31-landing-1212.md` (04:13Z wave audit for this seat; predecessor tier method) | 2026-12-12 | tool (within 60d) |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S8; first commit 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S7 | `studies/evidence-sha-discipline-1210.md` (three-SHA definitions reused for the squash-equivalence grading) | 2026-12-11 | method (within 2y) |
| S8 | `studies/git18-wave28-landing-1212.md` (03:13Z wave audit for this seat; predecessor method) | 2026-12-12 | tool (within 60d) |

8 dated sources; tool sources S1-S6 and S8 are within 60 days of
2026-12-12, method source S7 within 2 years. Hub note seconds
(claim/READY/SEEN/FIX and any mirror lag) are absent (NIC) wherever graded
above; nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave38-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git18-wave38-landing-1212.md` must exit 0 with no STALE line;
`git status` shows only this file added by this row.

## FILES

- studies/git18-wave38-landing-1212.md (new; this file — the only file changed)
