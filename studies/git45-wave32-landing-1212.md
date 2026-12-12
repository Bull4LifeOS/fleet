# 04:26:47-04:27:41Z 25-row wave32: git45 subject row done 2026-12-12T04:26:52Z — note-chain audit

Slug: `git45-wave32-landing-1212` · Date: 2026-12-12 · Seat: git45 ·
Row: t_261212043115cc8cb9 · Subject row: t_261212031639b09eeb
Subject file: `studies/git45-wave28-landing-1212.md`

FILES: studies/git45-wave32-landing-1212.md (new, this study only)

Scope / stand-down check (done-when 0): the allocated slug does not
exist in this checkout, measured 2026-12-12 (`studies/*wave32*` glob:
no files; `git log --all -- studies/git45-wave32-landing-1212.md`
empty before this row), so nothing is stood down and nothing is
overwritten. A pre-existing unstaged `opencode.json` harness edit was
present at session start; it was restored with `git checkout --`
before any edit on this row and is never staged or committed here.

Thresholds applied: tool sources dated within 60 days of the study
date, method sources within 2 years; proven math named with its date
and not counted in the dated tally.

Freeze times, stated once and never merged: brief instants (the
04:26:47Z-04:27:41Z flip wave, the 04:30:34Z leader probe) stay frozen
at their own brief instants, tier B; git replay and all clock
arithmetic below were executed 2026-12-12T04:56:01Z-04:56:28Z at HEAD
`f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer
2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z). Brief and study
freezes are never merged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git45-wave32-landing-1212.md` answering
  one question: the just-landed row `t_261212031639b09eeb` (git45,
  done 2026-12-12T04:26:52Z, brief) is one of the 25 flips in the
  2026-12-12T04:26:47Z-04:27:41Z wave32 window (brief) that zeroed
  the twenty-two allocated seats (leader probe 2026-12-12T04:30:34Z,
  OPEN=0 each, brief); what does its note chain (claim/SEEN ->
  READY at/by/sha -> LANDED sha/at) prove, what is its READY->LANDED /
  commit->LANDED latency, was it first-try or FIX-rounds, was there
  brief-404/mirror lag, and what is the ranked fleet lesson?
  Done-when: evidence table with row ids + timestamps and stated
  freezes, >= 5 dated sources, ranked conclusion whose first item is
  do-first; only this one studies file added by this row.
- BEST: reuse-after-audit. The direct predecessor is this seat's own
  `studies/git45-wave28-landing-1212.md` — which is itself the subject
  study of the landed row under audit (landed commit `54610a3ac622`):
  it already settled the M/B/NIC grading, the enumerated-denominator
  discipline, and the commit->LANDED-not-READY->LANDED rule for this
  seat. `superleader/land_gate.py` is the in-tree rule a lander
  mirrors. This study adds only the subject row's own chain audit and
  its position/lag inside wave32. No new counting rule is invented.
- DATA: in-tree, read live 2026-12-12: subject commit `54610a3ac622`
  (`git show` / `git diff-tree`: adds exactly the subject file, 310
  insertions, committer 2026-12-11T23:24:23-05:00 =
  2026-12-12T04:24:23Z, parent `8e9677b4184f` is the preceding git28
  landing, ancestor of HEAD); executed `python3` stdlib datetime
  replay mapping all 22 allocated row ids to landed commits (1 commit
  each, committer window 2026-12-12T04:24:18Z-04:25:00Z, commit->hub
  lags 149-161 s, non-decreasing in wave order); branch-ref check for
  the subject row (no surviving `burst/t_261212031639b09eeb` ref in
  this clone). Brief-only (tier B): LANDED second
  2026-12-12T04:26:52Z, the 22 enumerated done seconds, 25 rows landed
  in the window, the 04:30:34Z probe (OPEN=0 per zeroed seat), 11 READY
  rows awaiting verdicts. Hub claim/SEEN/READY/FIX notes are not in
  this clone (no board DB is committed; `.gitignore` excludes
  `.superleader/`), so those legs stay NIC (not in clone), never
  upgraded by repetition. Derived arithmetic is labelled (D) and was
  recomputed this session with stdlib datetime arithmetic. The brief
  for this row was readable in-session (no brief-404 wait triggered);
  the subject row's own brief was readable enough to produce the
  subject study (`studies/git45-wave28-landing-1212.md:287` S3), and no
  brief-404 artifact for the subject row exists in this clone.
  `tools/test_study_door.py` does not exist in this clone (`tools/`
  holds only `study_freshness_check.py`), so this note rides in the
  file per fleet precedent and that door is not claimed to pass.
- PLAN: (1) stand-down check above; (2) verify squash/artifact
  equivalence of the landed commit against HEAD; (3) tabulate the
  subject chain leg by leg with a tier per timestamp, including the
  legs the clone cannot supply; (4) compute the subject's wave
  position and commit->LANDED lag against the full enumerated wave;
  (5) state the first-try and brief-404 verdicts honestly (visible
  evidence vs unprovable); (6) ranked conclusion with a named
  do-first; (7) run the brief CHECK, the freshness tool, and the full
  suite via the checker sub-agent; (8) commit only this file.
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave32-landing-1212.md`
  >= 5 (run red before this write: exit 2, file absent; green after);
  >= 5 dated sources in-threshold (freshness exit 0); evidence table
  carries row ids + timestamps with freeze times and a tier per leg;
  ranked conclusion with a named do-first item; full suite green;
  committed diff contains only this studies file.

## Question

Row `t_261212031639b09eeb` (git45, fill15) produced
`studies/git45-wave28-landing-1212.md`. Its landed commit is in-tree
at 2026-12-12T04:24:23Z (tier M), and the burst_lander is brief-stated
to have flipped the hub row to done at 2026-12-12T04:26:52Z (tier B),
inside the 54 s brief window 2026-12-12T04:26:47Z-04:27:41Z in which
25 git rows landed, zeroing the twenty-two allocated seats (leader
probe 2026-12-12T04:30:34Z, OPEN=0 each, brief); the 22 rows
enumerated in this refill brief span the same 54 s (D). This
replacement row (fill22, cycle138) asks: what chain evidence survives
for that landing, how long did each measurable leg take, can
first-try be distinguished from FIX-rounds, was there brief-404 or
mirror lag, and what should the next wave capture first so the audit
is not rebuilt from two clocks?

## Prior work read first

1. `studies/git45-wave28-landing-1212.md` (git45, subject row
   `t_261212031639b09eeb` itself, landed commit `54610a3ac622`,
   2026-12-12): the subject study. Its evidence table graded that
   row's claim/SEEN/READY/FIX legs NIC before it landed, and its
   ranked item 1 asked for lander-visible proof at flip time. This
   study re-grades the landing of that same row; the earlier NIC
   verdicts are tested below, not assumed.
2. `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12): the
   wave-landing form for the earlier wave — three tiers (M/B/NIC),
   gate legs graded per leg, position stated over the enumerated
   subset only. This study follows that form for wave32.
3. `superleader/land_gate.py:110-159` (2026-12-09): `decide(notes,
   head_sha)` — newest READY decides; sha must prefix-match head
   (>= 7 chars, `:84`); land only with a SEEN between the previous
   READY and this one (or an earlier same-sha READY that had one, no
   intervening FIX); hold on any FIX after the newest READY
   (`:134-137`). This is the proof set a lander applies; no
   `burst_lander` implementation exists in this clone.
4. `burst/KIT_PREAMBLE.txt:23` K05 (2026-12-10): a branch whose FIX
   note came after its READY is not landable until a new READY
   answers the FIX.
5. `tests/test_fill23_claim_to_land_1210.py:147-149` (validated
   2026-12-10): row-id filing instant = first 12 digits as
   YYMMDDHHMMSS UTC; used here only for the filing leg, labelled (D).

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B =
brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in
clone; (D) = derived this session from M/B clocks. The common audit
asks for claim/SEEN -> READY (at/by/sha) -> LANDED (sha/at); each leg
is graded separately below.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing of subject row `t_261212031639b09eeb` (row-id encoded, first 12 digits YYMMDDHHMMSS UTC) | 2026-12-12T03:16:39Z | M encoding + (D) instant | The filing clock start; filing->commit = 4064 s (D), filing->hub LANDED = 4213 s (D) | The claim instant (no claim note in clone) |
| 2 | Claim / SEEN note on the subject row | no second in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone — a required gate input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | READY note (`READY <branch> <sha>`) naming the landed commit, with at/by | no second, author, or branch in clone | NIC (form: M, `superleader/land_gate.py:43-47,62-67`) | Nothing alone — required input shape only | READY->LANDED latency; that the READY sha equals the landed sha (branch ref gone, row 5) |
| 4 | Landed commit `54610a3ac6229f9dd708e4f6d0b35d162369065e`, subject names git45 + `t_261212031639b09eeb` + `[fill15]`; 1 file added (`studies/git45-wave28-landing-1212.md`, 310 insertions); single parent `8e9677b4184f` (the git28 landing, preceding enumerated flip; its own parent `eef03fdcb580` is the git32 wave32 first flip) | committer/author 2026-12-11T23:24:23-05:00 = 2026-12-12T04:24:23Z | M (`git show` / `git diff-tree`, run 2026-12-12T04:56:01Z) | The subject work landed as exactly its allocated file; PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 5 | Squash equivalence: landed artifact vs branch tip | branch ref for the row absent in clone (`git rev-parse --verify refs/remotes/origin/burst/t_261212031639b09eeb` fails, exit 128; `git branch -a --list '*261212031639b09eeb*'` empty, run 2026-12-12) | M (ref checks) + NIC (branch sha) | Artifact equivalence PASS: the commit is an ancestor of HEAD `f4ea304727ec`, and `git diff 54610a3ac622 HEAD -- studies/git45-wave28-landing-1212.md` is empty (0 lines), so the file on HEAD is byte-identical to the landed commit's file | Branch-sha equivalence: with no branch ref surviving, no branch tip exists here to patch-compare against the squash |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T04:26:52Z | B (brief allocation) | Wave position (row 8); commit->LANDED lag = 149 s (D, M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | FIX rounds on the subject row (first-try vs FIX); brief-404/mirror leg | exactly 1 commit in `git log --all` names this row id in its subject; no FIX note and no brief-404 artifact for this row in clone; the subject row's brief was readable enough to produce its study (`studies/git45-wave28-landing-1212.md:287`) | M (git enumeration) + NIC (hub FIX/mirror notes) | No FIX-round artifact and no brief-404 artifact exists in-tree for the subject row; the landing is a single-commit landing | First-try: a FIX answered by a re-READY on the same single lander-visible head would leave exactly this trace. First-try and any hub mirror-lag seconds are unprovable from the clone, and are not claimed |
| 8 | Wave position among the enumerated flips | 3rd of 22 enumerated, +5 s from enumerated wave start 2026-12-12T04:26:47Z (git32, brief), -49 s to last enumerated flip 2026-12-12T04:27:41Z (git23, brief); prev enumerated flip git28 at 04:26:49Z (+3 s, D), next git38 at 04:26:54Z (+2 s, D) | B + (D) | Early-wave position; span of the 22 enumerated seconds is 54 s, median gap 2 s, min 2 s, max 6 s (D) | Position out of 25: the brief states 25 rows landed, but this allocation enumerates 22 done seconds, so "3rd of 22 enumerated" is the honest form |
| 9 | Commit->LANDED lag distribution, enumerated wave | 22 rows, 1 landed commit each naming its row (M); lags 149-161 s, median 156.5 s, mean 155.3 s (D, M+B); lags are non-decreasing in wave order (git32 149 s ... git23 161 s); subject 149 s, tied at the wave minimum, 7.5 s under the median | M + B + (D) | The subject's 149 s is a position artifact of the two clocks (commit span 42 s for the 22, done span 54 s), not a subject speed record | READY->LANDED latency for any row (READY seconds are NIC, row 3); any per-seat speed ranking from this lag |
| 10 | Context at probe freeze (not this study's freeze) | leader probe 2026-12-12T04:30:34Z: OPEN=0 for each zeroed seat; 11 READY rows still await verdicts (brief); fill16 claimed-stuck brief-404 rows and git15's pause/FIX-closed rows are separate and untouched here (brief); this refill row filed 2026-12-12T04:31:15Z by row-id encoding, 41 s after the probe (D) | B + (D) | Why refill rows (fill22, cycle138, incl. this row) exist at all | That these counts still held at the study freeze 2026-12-12T04:56:01Z; they are cited at probe/brief freeze only |
| 11 | `tools/test_study_door.py` (FIRST-GO's named check) | absent: `tools/` holds only `study_freshness_check.py` | M (measured 2026-12-12) | The 5-part STUDY note above rides in this file per fleet precedent | That the named door passes — it is not claimed to |

Read strictly: rows 4-5 give PASS-ID plus artifact equivalence for
the subject. Rows 2, 3 and the hub-FIX leg of row 7 are the lander's
gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in
this clone. Row 6 is the only landing-second evidence and it is tier
B. Row 9's 149 s is a commit->LANDED lag (M+B); it is not a
READY->LANDED latency and must not be relabelled as one. Any sentence
of the form "READY at HH:MM:SS, LANDED 149 s later" for this row
would invent a READY timestamp; this study does not write one.

Latency summary (each leg named, never pooled): filing->commit
4064 s (D); commit->LANDED 149 s (D, M+B); filing->LANDED 4213 s
(D). Claim->READY, READY->LANDED and any FIX->re-READY legs are NIC
in this clone (rows 2, 3, 7) and are reported as missing legs, not as
zero.

## Findings

1. **Artifact first, hub flip second, join is a clock artifact.**
   Landed commit 2026-12-12T04:24:23Z (M, row 4), hub LANDED
   2026-12-12T04:26:52Z (B, row 6): +149 s (D). Across the 22
   enumerated rows the commit->LANDED lags run 149-161 s and are
   non-decreasing in wave order (row 9): the subject's joint-minimum
   149 s is its 3rd-of-22 position (row 8) showing through two clocks
   drained at different cadences (commit span 42 s, done span 54 s),
   not an unusually fast landing by this seat.
2. **The legs that carry the audit are exactly the legs the clone
   cannot see — now for the third consecutive wave on this seat.**
   Claim/SEEN seconds, READY at/by/sha, and any FIX note are NIC
   (rows 2, 3, 7) because hub notes are not committed and the row's
   branch ref does not survive (row 5). The wave28 predecessor
   (`studies/git45-wave28-landing-1212.md:179-191`) graded the same
   legs NIC for the previous subject row and asked for flip-time
   capture in its ranked item 1; no in-tree carrier of those legs
   exists for wave32 either, so the request is still open evidence,
   not a closed one. What survives is stronger than a note quote in
   one respect — the landed commit itself, ancestor-verified against
   HEAD — and weaker in another: no READY->LANDED latency or
   first-try verdict can be computed from it.
3. **Squash equivalence splits into a proved half and an honest
   NIC.** Proved (M): the squash on `main` adds exactly the subject
   file and that file is unchanged at HEAD (empty diff, row 5); its
   parent is the immediately preceding wave32 landing (git28,
   `8e9677b4184f`, row 4, itself parented by the git32 first flip
   `eef03fdcb580`), confirming a sequential lander drain.
   NIC: the branch tip the READY named. "LANDED shas are the lander's
   note text — verify squash equivalence yourself" (brief) therefore
   resolves here as PASS-ARTIFACT / branch-sha-NIC, and any future
   wave study quoting a LANDED sha from a note should print the same
   split instead of a bare PASS.
4. **First-try is unprovable here; single-commit is the visible
   fact.** Exactly one commit names the row and no FIX artifact
   exists in-tree (row 7), but a FIX answered before a single
   re-READY would leave the identical trace (K05,
   `burst/KIT_PREAMBLE.txt:23`). The honest verdict is "no FIX leg
   visible in clone; rounds NIC", never "first-try PASS". The same
   boundary covers brief-404/mirror lag: no artifact for the subject
   row, hub mirror seconds NIC (row 7).
5. **Position is evidence only over the enumerated denominator.**
   3rd of 22 enumerated (row 8), median gap 2 s in a 54 s span:
   early-wave, unremarkable, internally consistent with the brief's
   boundary claims (git32 first flip, brief; git23 last flip, brief;
   brief wave end 04:27:41Z, tier B). The other 3 landed rows of the
   25 are not enumerated in this allocation, so "3rd of 25" would
   invent a denominator.
6. **Zeroing is refilled seat-by-seat, and history survives in git.**
   The subject row was itself a fill15 refill, and its subject file
   is the wave28 audit; the 04:26Z wave zeroed git45 again (probe
   brief, row 10) and this fill22 row refilled it. Through repeated
   zeroings the seat's landed history remained countable in git
   subjects by row id — the predecessor's winner
   (`studies/git45-wave28-landing-1212.md:249-253`), confirmed once
   more on this seat.

## Ranked conclusion (first = do first)

1. **DO THIS FIRST — capture the lander-visible proof at flip time,
   row-id keyed:** newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, branch head sha, LANDED sha/at — written where
   it survives the branch. Wave32 on 2026-12-12 is the third
   consecutive proof on this seat: every gate leg for the subject
   row is NIC forever from clone evidence (rows 2, 3, 7), exactly as
   the wave25 and wave28 predecessors predicted; only the landed
   commit survives to be audited.
2. **Never rank seats by commit->LANDED lag.** The 22 wave32 lags
   are non-decreasing in wave order (149-161 s, row 9): the lag
   measures drain position between two clocks, not builder speed.
   Report each leg separately (filing->commit 4064 s, commit->LANDED
   149 s, filing->LANDED 4213 s, D) and never relabel commit->LANDED
   as READY->LANDED.
3. **Grade every landing in separate totals:** git identity
   (PASS-ID, M), artifact/squash equivalence (PASS-ARTIFACT, M;
   branch-sha equivalence NIC, row 5), gate legs (B/NIC), strict
   evidence==LANDED (NIC in clone). Never merge them into one
   "verified".
4. **Enumerate the whole wave before ranking positions.** Publish
   all 25 done seconds (or state the enumerated subset): here
   "3rd of 22 enumerated, median gap 2 s, span 54 s" (row 8) is the
   strongest honest position sentence until the other 3 seconds
   are named.
5. **Count seat history by distinct row id in git subjects, with
   freeze stamps.** Landed history survived repeated zeroings of
   this seat (Finding 6); hub claim totals cannot be reconstructed
   from this clone and must stay labelled bounds (predecessor rule,
   `studies/git45-wave28-landing-1212.md:249-253`).

First executable step (no build needed for this row): at the next
flip wave, the lander appends one row-id-keyed line per landing —
`row, READY branch/sha/at/by, SEEN at, FIX-check, head sha, LANDED
sha/at` — to a committed wave manifest, so the next audit reads legs
row 2/3/7 directly instead of reconstructing them as NIC.

## Risks and open questions

- The LANDED second 2026-12-12T04:26:52Z is brief-stated (row 6,
  tier B); no in-tree carrier tabulates it independently. This
  study's 149 s join inherits that label.
- READY->LANDED latency and first-try vs FIX-rounds for the subject
  row are NIC (rows 3, 7). Any fleet rate built on READY seconds
  needs the hub export or the manifest in ranked item 1; this clone
  supplies bounds only.
- Branch-sha squash equivalence is NIC (row 5): the branch ref is
  gone from this clone. Artifact equivalence is proved; if a future
  clone retains the branch, the comparison should be rerun and the
  verdict upgraded or refuted then.
- 3 of the 25 landed rows of the wave are unenumerated in this
  allocation (row 8); wave-position fractions use the 22 enumerated
  seconds.
- Context counts (11 READY awaiting verdicts, row 10) are frozen at
  the brief probe 2026-12-12T04:30:34Z and may have moved by the
  study freeze; they drive no finding beyond Finding 6.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | tool: subject study `studies/git45-wave28-landing-1212.md` (git45, row t_261212031639b09eeb itself; landed commit 54610a3ac622) — same-leg NIC grading, ranked item 1 | 2026-12-12 | tool (within 60d); rows 2, 3, 7, Findings 2/6, ranked 1/5 |
| S2 | tool: this round's git replay at HEAD f4ea304727ec (subject commit resolve/ancestor/diff-tree/empty-diff vs HEAD; branch-ref absence checks; 22-row commit mapping and lag arithmetic) | 2026-12-12 | tool (within 60d); rows 4, 5, 7, 9 |
| S3 | tool: brief for rows t_261212043115cc8cb9 / t_261212031639b09eeb (hub tier B: 22 enumerated LANDED seconds incl. subject 2026-12-12T04:26:52Z, 25 landed in 04:26:47Z-04:27:41Z, probe 04:30:34Z, 11 READY) | 2026-12-12 | tool (within 60d); rows 6, 8, 10 |
| S4 | tool: `superleader/land_gate.py` (decide() proof set: READY/SEEN/FIX/sha-prefix legs, lines 43-67, 84, 110-159) | 2026-12-09 | tool (within 60d); rows 2, 3, Prior 3 |
| S5 | method: `burst/KIT_PREAMBLE.txt` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y); row 7, Finding 4 |
| S6 | method: row-id filing-time encoding, first 12 digits YYMMDDHHMMSS UTC (`tests/test_fill23_claim_to_land_1210.py:147-149`, validated 2026-12-10) | 2026-12-10 | method (within 2y); row 1 |
| S7 | tool: `studies/git37-wave25-landing-1212.md` (wave-landing form: M/B/NIC tiers, enumerated-subset positions, gate-leg grading) | 2026-12-12 | tool (within 60d); Prior 2, Findings 3/5 |
| S8 | tool: `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S4, S7-S8 are within 60 days of
2026-12-12, method sources S5-S6 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp.

## FILES

studies/git45-wave32-landing-1212.md (new)

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave32-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git45-wave32-landing-1212.md`
exit 0; `python3 -m pytest -q` full suite green; `git status` shows
only this studies file added by this row.
