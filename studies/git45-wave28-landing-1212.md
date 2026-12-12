# 03:13-03:14Z 25-row wave28: git45 subject row done 2026-12-12T03:14:11Z — note-chain audit

Slug: `git45-wave28-landing-1212` · Date: 2026-12-12 · Seat: git45 ·
Row: t_261212031639b09eeb · Subject row: t_261212022445aec881
Subject file: `studies/git45-wave25-landing-1212.md`

FILES: studies/git45-wave28-landing-1212.md (new, this study only)

Scope / stand-down check (done-when 0): the allocated slug does not
exist in this checkout, measured 2026-12-12 (`git ls-files
studies/git45*` returns only the kelly refresh and the wave25 study;
`git log --all -- studies/git45-wave28-landing-1212.md` is empty), so
nothing is stood down and nothing is overwritten. This worktree carries
a pre-existing unstaged `opencode.json` harness edit (measured
2026-12-12: 1 file changed, 1 insertion, 1 deletion; seat runtime
config, not row work); it predates this row, is left untouched, and is
never staged or committed, following the precedent in
`studies/git45-wave25-landing-1212.md:13-18`.

Thresholds applied: tool sources dated within 60 days of the study
date, method sources within 2 years; proven math named with its date
and not counted in the dated tally.

Freeze times, stated once: brief instants (the 03:13:17Z-03:14:30Z
flip wave, the 03:16:09Z leader probe) are frozen at their own brief
instants and stay tier B; git replay and all clock arithmetic below
were executed 2026-12-12T03:56:33Z-03:56:46Z at HEAD
`a6574fd0790296ab6ce0027754260338c5213d8e` (committer
2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z). Brief and study
freezes are never merged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git45-wave28-landing-1212.md` answering
  one question: the just-landed row `t_261212022445aec881` (git45,
  done 2026-12-12T03:14:11Z, brief) is one of the 25 flips that zeroed
  the fifteen allocated seats in the
  2026-12-12T03:13:17Z-03:14:30Z wave28 window (brief); what does its
  note chain (claim/SEEN -> READY at/by/sha -> LANDED sha/at) prove,
  what is its READY->LANDED / commit->LANDED latency, was it
  first-try or FIX-rounds, and what is the ranked fleet lesson?
  Done-when: evidence table with row ids + timestamps and stated
  freezes, >= 5 dated sources, ranked conclusion whose first item is
  do-first; only this one studies file added by this row.
- BEST: reuse-after-audit. The direct predecessor is this seat's own
  `studies/git45-wave25-landing-1212.md` — which is itself the subject
  study of the landed row under audit (landed commit `14fafebe2435`):
  it already settled the M/B/NIC grading, the enumerated-denominator
  discipline, and the commit->LANDED-not-READY->LANDED rule for this
  seat. `superleader/land_gate.py` is the in-tree rule a lander
  mirrors. This study adds only the subject row's own chain audit and
  its position/lag inside wave28. No new counting rule is invented.
- DATA: in-tree, read live 2026-12-12: subject commit `14fafebe2435`
  (`git show` / `git diff-tree`: adds exactly the subject file, 301
  insertions, committer 2026-12-11T22:10:34-05:00 =
  2026-12-12T03:10:34Z, parent `624ce39a8e57` is the git42 wave28
  landing, ancestor of HEAD and of `main`); executed `git log --all`
  mapping all 15 allocated row ids to landed commits (1 commit each,
  committer window 2026-12-12T03:09:23Z-03:11:05Z, commit->hub lags
  201-234 s); branch-ref checks for the subject row (no local or
  remote `burst/t_261212022445aec881` ref in this clone). Brief-only
  (tier B): LANDED second 2026-12-12T03:14:11Z, the 15 enumerated
  done seconds, the 03:16:09Z probe (OPEN=0 per zeroed seat), ~35
  READY rows awaiting verdicts (READYs 03:01Z-03:11Z). Hub
  claim/SEEN/READY/FIX notes are not in this clone (no board DB is
  committed; `.gitignore` excludes `.superleader/`), so those legs
  stay NIC (not in clone), never upgraded by repetition. Derived
  arithmetic is labelled (D) and was recomputed this session with
  stdlib datetime arithmetic. `tools/test_study_door.py` does not
  exist in this clone (`tools/` holds only
  `study_freshness_check.py`), so this note rides in the file per
  fleet precedent and that door is not claimed to pass.
- PLAN: (1) stand-down check above; (2) verify squash/artifact
  equivalence of the landed commit against HEAD; (3) tabulate the
  subject chain leg by leg with a tier per timestamp, including the
  legs the clone cannot supply; (4) compute the subject's wave
  position and commit->LANDED lag against the full enumerated wave;
  (5) state the first-try verdict honestly (visible evidence vs
  unprovable); (6) ranked conclusion with a named do-first;
  (7) run the brief CHECK, the freshness tool, and the full suite via
  the checker sub-agent; (8) commit only this file (never the
  pre-existing `opencode.json` edit).
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave28-landing-1212.md`
  >= 5; >= 5 dated sources in-threshold (freshness exit 0); evidence
  table carries row ids + timestamps with freeze times and a tier per
  leg; ranked conclusion with a named do-first item; full suite
  green; committed diff contains only this studies file (the
  `opencode.json` harness edit stays unstaged, not committed).

## Question

Row `t_261212022445aec881` (git45, fill24 cycle124) produced
`studies/git45-wave25-landing-1212.md`. Its landed commit is in-tree
at 2026-12-12T03:10:34Z (tier M), and the burst_lander is brief-stated
to have flipped the hub row to done at 2026-12-12T03:14:11Z (tier B),
inside the 73 s brief window 2026-12-12T03:13:17Z-03:14:30Z in which
25 git rows landed, zeroing the fifteen allocated seats (leader probe
2026-12-12T03:16:09Z, OPEN=0 each, brief); the 15 rows enumerated in
this refill brief span 03:13:17Z-03:14:28Z (71 s, D). This replacement
row (fill15, cycle130) asks: what chain evidence survives for that
landing, how long did each measurable leg take, can first-try be
distinguished from FIX-rounds, and what should the next wave capture
first so the audit is not rebuilt from two clocks?

## Prior work read first

1. `studies/git45-wave25-landing-1212.md` (git45, subject row
   `t_261212022445aec881` itself, landed commit `14fafebe2435`,
   2026-12-12): the subject study. Its evidence table (rows 2, 3, 7
   there) graded this row's claim/SEEN/READY/FIX legs NIC before it
   landed, and its ranked item 1 asked for lander-visible proof at
   flip time. This study re-grades the landing of that same row; the
   earlier NIC verdicts are tested below, not assumed.
2. `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12): the
   wave-landing form for the earlier 01:27Z wave — three tiers
   (M/B/NIC), gate legs graded per leg, position stated over the
   enumerated subset only. This study follows that form for wave28.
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
| 1 | Filing of subject row `t_261212022445aec881` (row-id encoded, first 12 digits YYMMDDHHMMSS UTC) | 2026-12-12T02:24:45Z | M encoding + (D) instant | The filing clock start; filing->commit = 2749 s (D), filing->hub LANDED = 2966 s (D) | The claim instant (no claim note in clone) |
| 2 | Claim / SEEN note on the subject row | no second in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone — a required gate input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | READY note (`READY <branch> <sha>`) naming the landed commit, with at/by | no second, author, or branch in clone | NIC (form: M, `superleader/land_gate.py:43-47,62-67`) | Nothing alone — required input shape only | READY->LANDED latency; that the READY sha equals the landed sha (branch ref gone, row 5) |
| 4 | Landed commit `14fafebe2435b9ce2aa7d4d34c9159f56448f292`, subject names git45 + `t_261212022445aec881` + `[fill24]`; 1 file added (`studies/git45-wave25-landing-1212.md`, 301 insertions); single parent `624ce39a8e57` (the git42 wave28 landing) | committer/author 2026-12-11T22:10:34-05:00 = 2026-12-12T03:10:34Z | M (`git show` / `git diff-tree`, run 2026-12-12T03:56:33Z) | The subject work landed as exactly its allocated file; PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 5 | Squash equivalence: landed artifact vs branch tip | branch ref for the row absent in clone (`git rev-parse --verify refs/remotes/origin/burst/t_261212022445aec881` exit 128; `git branch -a --list '*261212022445aec881*'` empty; `git ls-remote origin 'burst/t_261212022445aec881*'` empty, run 2026-12-12) | M (ref checks) + NIC (branch sha) | Artifact equivalence PASS: the commit is an ancestor of HEAD `a6574fd07902` and of `main`, and `git diff 14fafebe2435 HEAD -- studies/git45-wave25-landing-1212.md` is empty (exit 0), so the file on HEAD is byte-identical to the landed commit's file | Branch-sha equivalence: with no branch ref surviving, no branch tip exists here to patch-compare against the squash |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T03:14:11Z | B (brief allocation) | Wave position (row 8); commit->LANDED lag = 217 s (D, M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | FIX rounds on the subject row (first-try vs FIX) | no FIX note in clone; exactly 1 commit in `git log --all` names this row id in its subject | M (git enumeration) + NIC (hub FIX notes) | No FIX-round artifact exists in-tree; the landing is a single-commit landing | First-try: a FIX answered by a re-READY on the same single lander-visible head would leave exactly this trace. First-try is unprovable from the clone, and is not claimed |
| 8 | Wave position among the enumerated flips | 11th of 15 enumerated, +54 s from enumerated wave start 2026-12-12T03:13:17Z (git11, brief), -17 s to last enumerated flip 2026-12-12T03:14:28Z (git47, brief) and -19 s to brief wave end 2026-12-12T03:14:30Z; prev enumerated flip git42 at 03:14:07Z (+4 s, D), next git19 at 03:14:17Z (+6 s, D) | B + (D) | Late-wave position; span of the 15 enumerated seconds is 71 s, median gap 4.5 s, min 2 s, max 12 s (D) | Position out of 25: the brief states 25 rows landed, but this allocation enumerates 15 done seconds, so "11 of 15 enumerated" is the honest form |
| 9 | Commit->LANDED lag distribution, enumerated wave | 15 rows, 1 landed commit each naming its row (M); lags 201-234 s, median 212 s, mean 211.3 s (D, M+B); subject 217 s | M + B + (D) | The subject's 217 s is typical, 5 s over the wave median — a lander-drain cadence, not a subject anomaly | READY->LANDED latency for any row (READY seconds are NIC, row 3) |
| 10 | Context at probe freeze (not this study's freeze) | leader probe 2026-12-12T03:16:09Z, 118 s after the subject flip (D): OPEN=0 for each zeroed seat; ~35 READY rows still await verdicts (READYs 03:01Z-03:11Z); fill3 rows claimed-stuck and git15's pause/FIX rows are separate and untouched here (brief) | B | Why refill rows (fill15, cycle130, incl. this row, filed 2026-12-12T03:16:39Z by row-id encoding, D) exist at all | That these counts still held at the study freeze 2026-12-12T03:56:33Z; they are cited at probe freeze only |
| 11 | `tools/test_study_door.py` (FIRST-GO's named check) | absent: `tools/` holds only `study_freshness_check.py` | M (measured 2026-12-12) | The 5-part STUDY note above rides in this file per fleet precedent | That the named door passes — it is not claimed to |

Read strictly: rows 4-5 give PASS-ID plus artifact equivalence for
the subject. Rows 2, 3 and the hub-FIX leg of row 7 are the lander's
gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in
this clone. Row 6 is the only landing-second evidence and it is tier
B. Row 9's 217 s is a commit->LANDED lag (M+B); it is not a
READY->LANDED latency and must not be relabelled as one. Any sentence
of the form "READY at HH:MM:SS, LANDED 217 s later" for this row
would invent a READY timestamp; this study does not write one.

Latency summary (each leg named, never pooled): filing->commit
2749 s (D); commit->LANDED 217 s (D, M+B); filing->LANDED 2966 s
(D). Claim->READY, READY->LANDED and any FIX->re-READY legs are NIC
in this clone (rows 2, 3, 7) and are reported as missing legs, not as
zero.

## Findings

1. **Artifact first, hub flip second, tight join.** Landed commit
   2026-12-12T03:10:34Z (M, row 4), hub LANDED 2026-12-12T03:14:11Z
   (B, row 6): +217 s (D). The subject sits 5 s over the enumerated
   wave median lag (212 s, row 9) — the join is the wave's normal
   lander drain (all 15 lags 201-234 s), so neither an unusually fast
   nor an unusually slow landing hides in this row.
2. **The legs that carry the audit are exactly the legs the clone
   cannot see — now for the second consecutive wave on this seat.**
   Claim/SEEN seconds, READY at/by/sha, and any FIX note are NIC
   (rows 2, 3, 7) because hub notes are not committed and the row's
   branch ref does not survive (row 5). The wave25 predecessor
   (`studies/git45-wave25-landing-1212.md:142-148,153-167`) graded
   the same legs NIC for the previous subject row and asked for
   flip-time capture in its ranked item 1; no in-tree carrier of
   those legs exists for wave28 either, so the request is still open
   evidence, not a closed one. What survives is stronger than a note
   quote in one respect — the landed commit itself, ancestor-verified
   against HEAD — and weaker in another: no READY->LANDED latency or
   first-try verdict can be computed from it.
3. **Squash equivalence splits into a proved half and an honest
   NIC.** Proved (M): the squash on `main` adds exactly the subject
   file and that file is unchanged at HEAD (empty diff, row 5); its
   parent is the immediately preceding wave28 landing (git42,
   `624ce39a8e57`, row 4), confirming a sequential lander drain.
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
   visible in clone; rounds NIC", never "first-try PASS".
5. **Position is evidence only over the enumerated denominator.**
   11th of 15 enumerated (row 8), median gap 4.5 s in a 71 s span:
   late-wave, unremarkable, internally consistent with the brief's
   boundary claims (git11 first flip, brief; git47 last enumerated;
   brief wave end 03:14:30Z, tier B). The other 10 landed rows of
   the 25 are not enumerated in this allocation, so "11 of 25" would
   invent a denominator.
6. **Zeroing is refilled seat-by-seat, and history survives in git.**
   The subject row was itself a fill24 refill, and its subject file
   is the wave25 audit; the 03:14Z wave zeroed git45 again (probe
   brief, row 10) and this fill15 row refilled it. Through both
   zeroings the seat's landed history remained countable in git
   subjects by row id — the predecessor's winner
   (`studies/git45-wave25-landing-1212.md:241-245`), confirmed once
   more on this seat.

## Ranked conclusion (first = do first)

1. **DO THIS FIRST — capture the lander-visible proof at flip time,
   row-id keyed:** newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, branch head sha, LANDED sha/at — written where
   it survives the branch. Wave28 on 2026-12-12 is the second
   consecutive proof on this seat: every gate leg for the subject
   row is NIC forever from clone evidence (rows 2, 3, 7), exactly as
   the wave25 predecessor predicted; only the landed commit survives
   to be audited.
2. **Report each leg separately; never pool legs and never relabel
   commit->LANDED as READY->LANDED.** This row: filing->commit
   2749 s, commit->LANDED 217 s (wave median 212 s), filing->LANDED
   2966 s (D), with claim/READY/FIX legs printed as NIC. A pooled
   or relabelled number would indict or acquit the wrong stage.
3. **Grade every landing in separate totals:** git identity
   (PASS-ID, M), artifact/squash equivalence (PASS-ARTIFACT, M;
   branch-sha equivalence NIC, row 5), gate legs (B/NIC), strict
   evidence==LANDED (NIC in clone). Never merge them into one
   "verified".
4. **Enumerate the whole wave before ranking positions.** Publish
   all 25 done seconds (or state the enumerated subset): here
   "11 of 15 enumerated, median gap 4.5 s, span 71 s" (row 8) is the
   strongest honest position sentence until the other 10 seconds
   are named.
5. **Count seat history by distinct row id in git subjects, with
   freeze stamps.** Landed history survived repeated zeroings of
   this seat (Finding 6); hub claim totals cannot be reconstructed
   from this clone and must stay labelled bounds (predecessor rule,
   `studies/git45-wave25-landing-1212.md:241-245`).

First executable step (no build needed for this row): at the next
flip wave, the lander appends one row-id-keyed line per landing —
`row, READY branch/sha/at/by, SEEN at, FIX-check, head sha, LANDED
sha/at` — to a committed wave manifest, so the next audit reads legs
row 2/3/7 directly instead of reconstructing them as NIC.

## Risks and open questions

- The LANDED second 2026-12-12T03:14:11Z is brief-stated (row 6,
  tier B); no in-tree carrier tabulates it independently. This
  study's 217 s join inherits that label.
- READY->LANDED latency and first-try vs FIX-rounds for the subject
  row are NIC (rows 3, 7). Any fleet rate built on READY seconds
  needs the hub export or the manifest in ranked item 1; this clone
  supplies bounds only.
- Branch-sha squash equivalence is NIC (row 5): the branch ref is
  gone from this clone. Artifact equivalence is proved; if a future
  clone retains the branch, the comparison should be rerun and the
  verdict upgraded or refuted then.
- 10 of the 25 landed rows of the wave are unenumerated in this
  allocation (row 8); wave-position fractions use the 15 enumerated
  seconds.
- Context counts (~35 READY awaiting verdicts, row 10) are frozen
  at the brief probe 2026-12-12T03:16:09Z and may have moved by the
  study freeze; they drive no finding beyond Finding 6.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | tool: subject study `studies/git45-wave25-landing-1212.md` (git45, row t_261212022445aec881 itself; landed commit 14fafebe2435) — same-leg NIC grading, ranked item 1 | 2026-12-12 | tool (within 60d); rows 2, 3, 7, Findings 2/6, ranked 1/5 |
| S2 | tool: this round's git replay at HEAD a6574fd07902 (subject commit resolve/ancestor/diff-tree/empty-diff vs HEAD; branch-ref absence checks; 15-row commit mapping and lag arithmetic) | 2026-12-12 | tool (within 60d); rows 4, 5, 7, 9 |
| S3 | tool: brief for rows t_261212031639b09eeb / t_261212022445aec881 (hub tier B: 15 enumerated LANDED seconds incl. subject 2026-12-12T03:14:11Z, 25 landed in 03:13:17Z-03:14:30Z, probe 2026-12-12T03:16:09Z, ~35 READY) | 2026-12-12 | tool (within 60d); rows 6, 8, 10 |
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

studies/git45-wave28-landing-1212.md (new)

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave28-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git45-wave28-landing-1212.md`
exit 0; `python3 -m pytest -q` full suite green; `git status` shows
only this studies file added by this row (the pre-existing
`opencode.json` harness edit remains unstaged).
