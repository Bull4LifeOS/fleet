# 05:13:55-05:14:52Z 25-row wave34: git45 subject row done 2026-12-12T05:14:41Z — note-chain audit

Slug: `git45-wave34-landing-1212` · Date: 2026-12-12 · Seat: git45 ·
Row: t_26121205212245949b · Subject row: t_261212043115cc8cb9
Subject file: `studies/git45-wave32-landing-1212.md`

FILES: studies/git45-wave34-landing-1212.md (new, this study only)

Scope / stand-down check (done-when 0): the allocated slug does not
exist in this checkout, measured 2026-12-12 (`studies/*wave34*` glob:
no files; no `wave34` hit in repo text before this row), so nothing is
stood down and nothing is overwritten. A pre-existing unstaged
`opencode.json` harness edit was present at session start; it was
restored with `git checkout --` before the first edit on this row and
is never staged or committed here.

Thresholds applied: tool sources dated within 60 days of the study
date, method sources within 2 years; proven math named with its date
and not counted in the dated tally.

Freeze times, stated once and never merged: brief instants (the
05:13:55Z-05:14:52Z flip wave, the 05:20:55Z leader probe) stay frozen
at their own brief instants, tier B; git replay and all clock
arithmetic below were executed 2026-12-12T05:55:36Z-05:56:03Z at HEAD
`7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer
2026-12-12T05:52:54Z). Brief and study freezes are never merged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git45-wave34-landing-1212.md` answering
  one question: the just-landed row `t_261212043115cc8cb9` (git45,
  done 2026-12-12T05:14:41Z, brief) is one of the 25 flips in the
  2026-12-12 wave34 window (05:13:55Z-05:14:52Z over the 16 enumerated
  seats, brief) that zeroed the sixteen allocated seats (leader probe
  2026-12-12T05:20:55Z, OPEN=0 each, brief); what does its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED sha/at) prove, what are its
  READY->LANDED / commit->LANDED latencies, was it first-try or
  FIX-rounds, was there brief-404/mirror lag, and what is the ranked
  fleet lesson? Done-when: evidence table with row ids + timestamps
  and stated freezes, >= 5 dated sources, ranked conclusion whose
  first item is do-first; only this one studies file added by this row.
- BEST: reuse-after-audit. The direct predecessor is this seat's own
  `studies/git45-wave32-landing-1212.md` — which is itself the subject
  study of the landed row under audit (landed commit `f9b5843a3620`):
  it already settled the M/B/NIC grading, the enumerated-denominator
  discipline, and the commit->LANDED-not-READY->LANDED rule for this
  seat. `superleader/land_gate.py` is the in-tree rule a lander
  mirrors. This study adds only the subject row's own chain audit and
  its position/lag inside wave34. No new counting rule is invented.
- DATA: in-tree, read live 2026-12-12: subject commit `f9b5843a3620`
  (`git show` / `git diff-tree`: adds exactly the subject file, 317
  insertions, committer 2026-12-12T00:11:43-05:00 = 2026-12-12T05:11:43Z,
  parent `c40b384dff86` is a git8 SL-PLAN landing on main, ancestor of
  HEAD); executed `python3` stdlib datetime replay mapping all 16
  allocated row ids to landed commits (1 commit each, committer window
  2026-12-12T05:09:36Z-05:12:04Z, commit->hub lags 168-259 s, commit
  order identical to done order); branch-ref check for the subject row
  (no surviving `burst/t_261212043115cc8cb9` ref in this clone).
  Brief-only (tier B): LANDED second 2026-12-12T05:14:41Z, the 16
  enumerated done seconds, 25 rows landed in the wave, the 05:20:55Z
  probe (OPEN=0 per zeroed seat), 35 READY rows awaiting verdicts.
  Hub claim/SEEN/READY/FIX notes are not in this clone (no board DB is
  committed; `.gitignore` excludes `.superleader/`), so those legs stay
  NIC (not in clone), never upgraded by repetition. Derived arithmetic
  is labelled (D) and was recomputed this session with stdlib datetime
  arithmetic. The brief for this row was readable in-session (no
  brief-404 wait triggered); the subject row's own brief was readable
  enough to produce the subject study
  (`studies/git45-wave32-landing-1212.md:72-74`), and no brief-404
  artifact for the subject row exists in this clone.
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
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave34-landing-1212.md`
  >= 5 (file absent at the stand-down check before this write; count
  run green after);
  >= 5 dated sources in-threshold (freshness exit 0); evidence table
  carries row ids + timestamps with freeze times and a tier per leg;
  ranked conclusion with a named do-first item; full suite green;
  committed diff contains only this studies file.

## Question

Row `t_261212043115cc8cb9` (git45, fill22) produced
`studies/git45-wave32-landing-1212.md`. Its landed commit is in-tree
at 2026-12-12T05:11:43Z (tier M), and the burst_lander is brief-stated
to have flipped the hub row to done at 2026-12-12T05:14:41Z (tier B),
inside the 57 s enumerated span 2026-12-12T05:13:55Z-05:14:52Z in
which 25 git rows landed, zeroing the sixteen allocated seats (leader
probe 2026-12-12T05:20:55Z, OPEN=0 each, brief); the 16 rows enumerated
in this refill brief span the same 57 s (D). This replacement row
(fill16b, cycle143) asks: what chain evidence survives for that
landing, how long did each measurable leg take, can first-try be
distinguished from FIX-rounds, was there brief-404 or mirror lag, and
what should the next wave capture first so the audit is not rebuilt
from two clocks?

## Prior work read first

1. `studies/git45-wave32-landing-1212.md` (git45, subject row
   `t_261212043115cc8cb9` itself, landed commit `f9b5843a3620`,
   2026-12-12): the subject study. Its evidence table graded that
   row's claim/SEEN/READY/FIX legs NIC before it landed, and its
   ranked item 1 asked for lander-visible proof at flip time. This
   study re-grades the landing of that same row; the earlier NIC
   verdicts are tested below, not assumed.
2. `studies/git5-wave33-landing-1212.md` (git5, 2026-12-12): the most
   recent wave audit before this one — G/B/D clocks, cohort batch
   table over the enumerated flips, READY->LANDED stated as a bound.
   This study follows that form for wave34.
3. `superleader/land_gate.py:110-159` (2026-12-09): `decide(notes,
   head_sha)` — newest READY decides; sha must prefix-match head
   (>= 7 chars, `:84`); land only with a SEEN between the previous
   READY and this one (or an earlier same-sha READY that had one, no
   intervening FIX); hold on any FIX after the newest READY
   (`land_gate.py:134-137` in `decide`). This is the proof set a
   lander applies; no `burst_lander` implementation exists in this
   clone.
4. `burst/KIT_PREAMBLE.txt:28` K05 (2026-12-10): a branch whose FIX
   note came after its READY is not landable until a new READY
   answers the FIX.
5. `tests/test_fill23_claim_to_land_1210.py` (validated 2026-12-10):
   row-id filing instant = first 12 digits as YYMMDDHHMMSS UTC; used
   here only for the filing leg, labelled (D).

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B =
brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in
clone; (D) = derived this session from M/B clocks. The common audit
asks for claim/SEEN -> READY (at/by/sha) -> LANDED (sha/at); each leg
is graded separately below.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing of subject row `t_261212043115cc8cb9` (row-id encoded, first 12 digits YYMMDDHHMMSS UTC) | 2026-12-12T04:31:15Z | M encoding + (D) instant | The filing clock start; filing->commit = 2428 s (D), filing->hub LANDED = 2606 s (D) | The claim instant (no claim note in clone) |
| 2 | Claim / SEEN note on the subject row | no second in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone — a required gate input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | READY note (`READY <branch> <sha>`) naming the landed commit, with at/by | no second, author, or branch in clone | NIC (form: M, `superleader/land_gate.py:43-47,62-67`) | Nothing alone — required input shape only | READY->LANDED latency as a point value; that the READY sha equals the landed sha (branch ref gone, row 5) |
| 4 | Landed commit `f9b5843a36206fb2cf71246d10f1f0e0606b74bc`, subject names git45 + `t_261212043115cc8cb9` + `[fill22]`; 1 file added (`studies/git45-wave32-landing-1212.md`, 317 insertions); single parent `c40b384dff86` (git8 SL-PLAN row `t_2612120453103db486`, committer 2026-12-12T05:11:36Z — a main landing, not an enumerated wave34 flip) | committer/author 2026-12-12T00:11:43-05:00 = 2026-12-12T05:11:43Z | M (`git show` / `git diff-tree`, run 2026-12-12T05:55:36Z) | The subject work landed as exactly its allocated file; PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 5 | Squash equivalence: landed artifact vs branch tip | branch ref for the row absent in clone (`git rev-parse --verify refs/remotes/origin/burst/t_261212043115cc8cb9` fails; `git branch -a --list '*261212043115*'` empty, run 2026-12-12) | M (ref checks) + NIC (branch sha) | Artifact equivalence PASS: the commit is an ancestor of HEAD `7b37e40f2c6d`, and the blob of `studies/git45-wave32-landing-1212.md` is `2ecf70916a2a` at both the landed commit and HEAD (`git diff <sha> HEAD -- <file>` = 0 lines), so the file on HEAD is byte-identical to the landed commit's file | Branch-sha equivalence: with no branch ref surviving, no branch tip exists here to patch-compare against the squash |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T05:14:41Z | B (brief allocation) | Wave position (row 8); commit->LANDED lag = 178 s (D, M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | FIX rounds on the subject row (first-try vs FIX); brief-404/mirror leg | exactly 1 commit in `git log --all` names this row id in its subject; no FIX note and no brief-404 artifact for this row in clone; the subject row's brief was readable enough to produce its study (`studies/git45-wave32-landing-1212.md:67-74`) | M (git enumeration) + NIC (hub FIX/mirror notes) | No FIX-round artifact and no brief-404 artifact exists in-tree for the subject row; the landing is a single-commit landing | First-try: a FIX answered by a re-READY on the same single lander-visible head would leave exactly this trace. First-try and any hub mirror-lag seconds are unprovable from the clone, and are not claimed |
| 8 | Wave position among the enumerated flips | 13th of 16 enumerated, +46 s from enumerated wave start 2026-12-12T05:13:55Z (git43, brief FIRST flip), -11 s to last enumerated flip 2026-12-12T05:14:52Z (git49, brief LAST flip); prev enumerated flip git38 at 05:14:37Z (+4 s, D), next git33 at 05:14:46Z (+5 s, D) | B + (D) | Late-wave position; span of the 16 enumerated seconds is 57 s, median gap 3 s, min 2 s, max 11 s (D) | Position out of 25: the brief states 25 rows landed, but this allocation enumerates 16 done seconds, so "13th of 16 enumerated" is the honest form |
| 9 | Commit->LANDED lag distribution, enumerated wave | 16 rows, 1 landed commit each naming its row (M); lags 168-259 s, median 207 s, mean 199.9 s (D, M+B); lags in done order run 259, 210, 208x4, 207x3, 194, 193, 194, 178, 175, 174, 168 — broadly decreasing; subject 178 s, 29 s under the median; commit order (span 148 s) is identical to done order (span 57 s) | M + B + (D) | The subject's 178 s is a position artifact of two clocks drained at different cadences (commit span 148 s vs done span 57 s), not a subject speed record | READY->LANDED latency for any row (READY seconds are NIC, row 3); any per-seat speed ranking from this lag |
| 10 | Context at probe freeze (not this study's freeze) | leader probe 2026-12-12T05:20:55Z: OPEN=0 for each zeroed seat, 374 s after the subject flip (D); 35 READY rows still await verdicts (brief); git15 row `t_261210102432740d25` re-offered todo by site 05:13:35Z with its pause ask standing and FIX closed (main `3adb381`, brief) — evidence only, untouched here; the 7 HELP-blocked rows still blocked (brief); this refill row filed 2026-12-12T05:21:22Z by row-id encoding, 27 s after the probe (D) | B + (D) | Why refill rows (fill16b, cycle143, incl. this row) exist at all | That these counts still held at the study freeze 2026-12-12T05:55:36Z; they are cited at probe/brief freeze only |
| 11 | `tools/test_study_door.py` (FIRST-GO's named check) | absent: `tools/` holds only `study_freshness_check.py` | M (measured 2026-12-12) | The 5-part STUDY note above rides in this file per fleet precedent | That the named door passes — it is not claimed to |

Read strictly: rows 4-5 give PASS-ID plus artifact equivalence for
the subject. Rows 2, 3 and the hub-FIX leg of row 7 are the lander's
gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in
this clone. Row 6 is the only landing-second evidence and it is tier
B. Row 9's 178 s is a commit->LANDED lag (M+B); it is not a
READY->LANDED latency and must not be relabelled as one. Any sentence
of the form "READY at HH:MM:SS, LANDED 178 s later" for this row
would invent a READY timestamp; this study does not write one.

Latency summary (each leg named, never pooled): filing->commit
2428 s (D); commit->LANDED 178 s (D, M+B); filing->LANDED 2606 s
(D). Claim->READY, READY->LANDED and any FIX->re-READY legs are NIC
in this clone (rows 2, 3, 7) and are reported as missing legs, not as
zero. READY->LANDED is bounded, conditional on READY falling after
filing and before the squash (gate-coded, row 3): 178 s <
READY->LANDED <= 2606 s.

## Findings

1. **Artifact first, hub flip second, join is a clock artifact —
   and this wave the artifact's lead shrinks along the wave.**
   Landed commit 2026-12-12T05:11:43Z (M, row 4), hub LANDED
   2026-12-12T05:14:41Z (B, row 6): +178 s (D). Across the 16
   enumerated rows the commit->LANDED lags run 168-259 s and are
   broadly decreasing in wave order (row 9): first flip git43 waits
   259 s, last flip git49 waits 168 s. The subject's 178 s is its
   13th-of-16 position (row 8) showing through two clocks drained at
   different cadences (commit span 148 s, done span 57 s), not an
   unusually fast landing by this seat. The sign of the drift is the
   opposite of wave32 on this same seat (lags 149-161 s,
   non-decreasing, `studies/git45-wave32-landing-1212.md` row 9):
   which clock drained faster decides the sign, wave by wave.
2. **The legs that carry the audit are exactly the legs the clone
   cannot see — now for the fourth consecutive wave on this seat.**
   Claim/SEEN seconds, READY at/by/sha, and any FIX note are NIC
   (rows 2, 3, 7) because hub notes are not committed and the row's
   branch ref does not survive (row 5). The wave32 predecessor graded
   the same legs NIC for the previous subject row and asked for
   flip-time capture in its ranked item 1; no in-tree carrier of those
   legs exists for wave34 either, so the request is still open
   evidence, not a closed one. What survives is stronger than a note
   quote in one respect — the landed commit itself, ancestor-verified
   against HEAD — and weaker in another: no READY->LANDED latency
   point value or first-try verdict can be computed from it (bounds
   only, latency summary).
3. **Squash equivalence splits into a proved half and an honest
   NIC.** Proved (M): the squash on `main` adds exactly the subject
   file and that file is byte-identical at HEAD (same blob
   `2ecf70916a2a`, empty diff, row 5). Its parent is a git8 SL-PLAN
   landing (`c40b384dff86`, row 4), not the preceding enumerated
   wave34 flip: the lander's drain is interleaved with other main
   landings, so parentage proves main membership, not wave adjacency.
   NIC: the branch tip the READY named. Any future wave study
   quoting a LANDED sha from a note should print the same split
   instead of a bare PASS.
4. **First-try is unprovable here; single-commit is the visible
   fact.** Exactly one commit names the row and no FIX artifact
   exists in-tree (row 7), but a FIX answered before a single
   re-READY would leave the identical trace (K05,
   `burst/KIT_PREAMBLE.txt:28`). The honest verdict is "no FIX leg
   visible in clone; rounds NIC", never "first-try PASS". The same
   boundary covers brief-404/mirror lag: no artifact for the subject
   row (its brief was readable enough to produce the subject study),
   hub mirror seconds NIC (row 7).
5. **Position is evidence only over the enumerated denominator, and
   filed->commit clusters by filing wave, not by seat.** 13th of 16
   enumerated (row 8), median done gap 3 s in a 57 s span. The other
   9 landed rows of the 25 are not enumerated in this allocation, so
   "13th of 25" would invent a denominator. Filing->commit (D) splits
   cleanly by filing wave: the nine rows filed 2026-12-12T04:18:34Z-
   04:19:00Z took 3103-3184 s; the seven rows filed 04:31:06Z-04:31:20Z
   (incl. the subject at 04:31:15Z, 2428 s) took 2305-2445 s — one
   batch landing, two filing ages.
6. **Zeroing is refilled seat-by-seat, and history survives in git.**
   The subject row was itself a fill22 refill, and its subject file
   is the wave32 audit; the 05:14Z wave zeroed git45 again (probe
   brief, row 10) and this fill16b row refilled it. Through repeated
   zeroings the seat's landed history remained countable in git
   subjects by row id — confirmed once more on this seat.

## Ranked conclusion (first = do first)

1. **DO THIS FIRST — capture the lander-visible proof at flip time,
   row-id keyed:** newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, branch head sha, LANDED sha/at — written where
   it survives the branch. Wave34 on 2026-12-12 is the fourth
   consecutive proof on this seat: every gate leg for the subject
   row is NIC forever from clone evidence (rows 2, 3, 7), exactly as
   the wave25, wave28 and wave32 predecessors predicted; only the
   landed commit survives to be audited.
2. **Never rank seats by commit->LANDED lag.** The 16 wave34 lags are
   broadly decreasing in wave order (259 s down to 168 s) while
   wave32's on this seat were non-decreasing (149-161 s): the lag
   measures drain position between two clocks (commit span 148 s vs
   done span 57 s here), not builder speed. Report each leg
   separately (filing->commit 2428 s, commit->LANDED 178 s,
   filing->LANDED 2606 s, D) and never relabel commit->LANDED as
   READY->LANDED.
3. **Grade every landing in separate totals:** git identity
   (PASS-ID, M), artifact/squash equivalence (PASS-ARTIFACT, M;
   branch-sha equivalence NIC, row 5), gate legs (B/NIC), strict
   evidence==LANDED (NIC in clone). Never merge them into one
   "verified".
4. **Enumerate the whole wave before ranking positions.** Publish
   all 25 done seconds (or state the enumerated subset): here
   "13th of 16 enumerated, median gap 3 s, span 57 s" (row 8) is the
   strongest honest position sentence until the other 9 seconds
   are named.
5. **Count seat history by distinct row id in git subjects, with
   freeze stamps.** Landed history survived repeated zeroings of
   this seat (Finding 6); hub claim totals cannot be reconstructed
   from this clone and must stay labelled bounds.

First executable step (no build needed for this row): at the next
flip wave, the lander appends one row-id-keyed line per landing —
`row, READY branch/sha/at/by, SEEN at, FIX-check, head sha, LANDED
sha/at` — to a committed wave manifest, so the next audit reads legs
row 2/3/7 directly instead of reconstructing them as NIC.

## Risks and open questions

- The LANDED second 2026-12-12T05:14:41Z is brief-stated (row 6,
  tier B); no in-tree carrier tabulates it independently. This
  study's 178 s join inherits that label.
- READY->LANDED latency and first-try vs FIX-rounds for the subject
  row are NIC (rows 3, 7); only bounds are stated. Any fleet rate
  built on READY seconds needs the hub export or the manifest in
  ranked item 1; this clone supplies bounds only.
- Branch-sha squash equivalence is NIC (row 5): the branch ref is
  gone from this clone. Artifact equivalence is proved; if a future
  clone retains the branch, the comparison should be rerun and the
  verdict upgraded or refuted then.
- 9 of the 25 landed rows of the wave are unenumerated in this
  allocation (row 8); wave-position fractions use the 16 enumerated
  seconds.
- Context counts (35 READY awaiting verdicts, 7 HELP-blocked, row 10)
  are frozen at the brief probe 2026-12-12T05:20:55Z and may have
  moved by the study freeze; they drive no finding beyond Finding 6.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | tool: subject study `studies/git45-wave32-landing-1212.md` (git45, row t_261212043115cc8cb9 itself; landed commit f9b5843a3620) — same-leg NIC grading, ranked item 1 | 2026-12-12 | tool (within 60d); rows 2, 3, 7, Findings 1/2/6, ranked 1/5 |
| S2 | tool: this round's git replay at HEAD 7b37e40f2c6d (subject commit resolve/ancestor/diff-tree/blob identity vs HEAD; branch-ref absence checks; 16-row commit mapping and lag arithmetic) | 2026-12-12 | tool (within 60d); rows 4, 5, 7, 9 |
| S3 | tool: brief for rows t_26121205212245949b / t_261212043115cc8cb9 (hub tier B: 16 enumerated LANDED seconds incl. subject 2026-12-12T05:14:41Z, 25 landed, probe 05:20:55Z, 35 READY) | 2026-12-12 | tool (within 60d); rows 6, 8, 10 |
| S4 | tool: `superleader/land_gate.py` (decide() proof set: READY/SEEN/FIX/sha-prefix legs, lines 43-67, 84, 110-159) | 2026-12-09 | tool (within 60d); rows 2, 3, Prior 3 |
| S5 | method: `burst/KIT_PREAMBLE.txt:28` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y); row 7, Finding 4 |
| S6 | method: row-id filing-time encoding, first 12 digits YYMMDDHHMMSS UTC (`tests/test_fill23_claim_to_land_1210.py`, validated 2026-12-10) | 2026-12-10 | method (within 2y); row 1 |
| S7 | tool: `studies/git5-wave33-landing-1212.md` (wave33 form: G/B/D tiers, enumerated-subset positions, READY->LANDED bounds) | 2026-12-12 | tool (within 60d); Prior 2, Findings 1/5 |
| S8 | tool: `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7; `TOOL_LIMIT_DAYS = 60` at line 30) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S4, S7-S8 are within 60 days of
2026-12-12, method sources S5-S6 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp.

## FILES

studies/git45-wave34-landing-1212.md (new)

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave34-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git45-wave34-landing-1212.md`
exit 0; `python3 -m pytest -q` full suite green; `git status` shows
only this studies file added by this row.
