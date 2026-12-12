# 02:12-02:13Z 25-row wave: git45 subject row done 2026-12-12T02:13:20Z — note-chain audit

Slug: `git45-wave25-landing-1212` · Date: 2026-12-12 · Seat: git45 ·
Row: t_261212022445aec881 · Subject row: t_2612120128241e591c
Subject file: `studies/overlap-second-landing-1212.md`

FILES: studies/git45-wave25-landing-1212.md (new, this study only)

Scope / stand-down check (done-when 0): the allocated slug does not
exist in this checkout, measured 2026-12-12 (`git ls-files
studies/git45*` returns only `studies/git45-kelly-study-refresh-1210b.md`;
`git log --all -- studies/git45-wave25-landing-1212.md` is empty), so
nothing is stood down and nothing is overwritten. This worktree carries
a pre-existing unstaged `opencode.json` harness edit (measured
2026-12-12: 1 file changed, 1 insertion, 1 deletion; seat runtime
config, not row work); it predates this row, is left untouched, and is
never staged or committed, following the precedent in
`studies/overlap-second-landing-1212.md:14-17`.

Thresholds applied: tool sources dated within 60 days of the study
date, method sources within 2 years; proven math named with its date
and not counted in the dated tally.

Freeze times, stated once: brief instants (the 02:12:49Z-02:13:47Z
flip wave, the 02:24:04Z leader probe) are frozen at their own brief
instants and stay tier B; git replay and all clock arithmetic below
were executed 2026-12-12T02:57:21Z-02:57:39Z at HEAD
`a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). Brief and study
freezes are never merged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git45-wave25-landing-1212.md` answering
  one question: the just-landed row `t_2612120128241e591c` (git45,
  done 2026-12-12T02:13:20Z, brief) is one of the 25 flips that zeroed
  24 seats in the 2026-12-12T02:12:49Z-02:13:47Z wave (brief); what
  does its note chain (claim/SEEN -> READY at/by/sha -> LANDED
  sha/at) prove, what is its READY->LANDED / commit->LANDED latency,
  was it first-try or FIX-rounds, and what is the ranked fleet lesson?
  Done-when: evidence table with row ids + timestamps and stated
  freezes, >= 5 dated sources, ranked conclusion whose first item is
  do-first; only this one studies file added by this row.
- BEST: reuse-after-audit. The direct predecessor is this seat's own
  `studies/overlap-second-landing-1212.md` (the subject study itself,
  landed commit `9be0535ec56a`): it already settled same-seat counting
  by distinct row id and the brief-label discipline for hub seconds.
  `superleader/land_gate.py` is the in-tree rule a lander mirrors, and
  the sibling `studies/git37-wave25-landing-1212.md` is the wave-form
  template. This study adds only the subject row's own chain audit and
  its position/lag inside this wave. No new counting rule is invented.
- DATA: in-tree, read live 2026-12-12: subject commit `9be0535ec56a`
  (`git show` / `git diff-tree`: adds exactly the subject file, 260
  insertions, committer 2026-12-11T21:10:02-05:00 =
  2026-12-12T02:10:02Z, ancestor of HEAD and of `main`); executed
  `git log --all` mapping all 24 allocated row ids to landed commits
  (1 commit each, committer window 2026-12-12T02:09:18Z-02:10:27Z,
  commit->hub lags 197-212 s); branch-ref checks for the subject row
  (no local or remote `burst/t_2612120128241e591c` ref in this clone).
  Brief-only (tier B): LANDED second 2026-12-12T02:13:20Z, the 24
  enumerated done seconds, the 02:24:04Z probe (OPEN=0 per zeroed
  seat), 30 READY rows awaiting verdicts, 7 HELP-blocked seats. Hub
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
  position and commit->hub lag against the full enumerated wave;
  (5) state the first-try verdict honestly (visible evidence vs
  unprovable); (6) ranked conclusion with a named do-first;
  (7) run the brief CHECK, the freshness tool, and the full suite via
  the checker sub-agent; (8) commit only this file (never the
  pre-existing `opencode.json` edit).
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave25-landing-1212.md`
  >= 5; >= 5 dated sources in-threshold (freshness exit 0); evidence
  table carries row ids + timestamps with freeze times and a tier per
  leg; ranked conclusion with a named do-first item; full suite
  green; committed diff contains only this studies file (the
  `opencode.json` harness edit stays unstaged, not committed).

## Question

Row `t_2612120128241e591c` (git45, fill8) produced
`studies/overlap-second-landing-1212.md`. Its landed commit is
in-tree at 2026-12-12T02:10:02Z (tier M), and the burst_lander is
brief-stated to have flipped the hub row to done at
2026-12-12T02:13:20Z (tier B), inside the 58 s span
2026-12-12T02:12:49Z-02:13:47Z (D, from the 24 enumerated brief
seconds) in which 25 git rows landed and 24 seats were zeroed; the
leader probe at 2026-12-12T02:24:04Z (brief) found OPEN=0 for each.
This replacement row (fill24 cycle124) asks: what chain evidence
survives for that landing, how long did each measurable leg take,
can first-try be distinguished from FIX-rounds, and what should the
next wave capture first so the audit is not rebuilt from two clocks?

## Prior work read first

1. `studies/overlap-second-landing-1212.md` (git45, subject row
   `t_2612120128241e591c` itself, landed commit `9be0535ec56a`,
   2026-12-12): the subject study. Its E8 row records this row's
   claim only as a brief-stated replacement after the earlier zeroing
   (`:135`), and its ranked winner (count a seat's landed rows by
   distinct row id, `:203-208`) is cited here, not re-litigated.
2. `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12): the
   wave-landing form for the earlier 01:27Z wave — three tiers
   (M/B/NIC), gate legs graded per leg, position stated over the
   enumerated subset only. This study follows that form for the
   02:12Z wave.
3. `superleader/land_gate.py:110-159` (2026-12-09): `decide(notes,
   head_sha)` — newest READY decides; sha must prefix-match head
   (>= 7 chars, `:139-143`); land only with a SEEN between the
   previous READY and this one (or an earlier same-sha READY that had
   one, no intervening FIX); hold on any FIX after the newest READY
   (`:134-137`). This is the proof set a lander applies; no
   `burst_lander` implementation exists in this clone.
4. `burst/KIT_PREAMBLE.txt:23` K05 (2026-12-10): a branch whose FIX
   note came after its READY is not landable until a new READY
   answers the FIX.
5. `tests/test_fill23_claim_to_land_1210.py:147-149` (2026-12-10):
   row-id filing instant = first 12 digits as YYMMDDHHMMSS UTC,
   validated; used here only for the filing leg, labelled (D).

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B =
brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in
clone; (D) = derived this session from M/B clocks. The common audit
asks for claim/SEEN -> READY (at/by/sha) -> LANDED (sha/at); each leg
is graded separately below.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing of subject row `t_2612120128241e591c` (row-id encoded, first 12 digits YYMMDDHHMMSS UTC) | 2026-12-12T01:28:24Z | M encoding + (D) instant | The filing clock start; filing->commit = 2498 s (D), filing->hub LANDED = 2696 s (D) | The claim instant (no claim note in clone) |
| 2 | Claim / SEEN note on the subject row | no second in clone | NIC (form: M, `superleader/land_gate.py:50-51,74-81`) | Nothing alone — a required gate input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | READY note (`READY <branch> <sha>`) naming the landed commit, with at/by | no second, author, or branch in clone | NIC (form: M, `superleader/land_gate.py:43-47,62-67`) | Nothing alone — required input shape only | READY->LANDED latency; that the READY sha equals the landed sha (branch ref gone, row 5) |
| 4 | Landed commit `9be0535ec56ad73dcb47fe8e285da9f01e4adcf7`, subject names git45 + `t_2612120128241e591c` + `[fill8]`; 1 file added (`studies/overlap-second-landing-1212.md`, 260 insertions); single parent `b067e24b512f` | committer/author 2026-12-11T21:10:02-05:00 = 2026-12-12T02:10:02Z | M (`git show` / `git diff-tree`, run 2026-12-12T02:57:21Z) | The subject work landed as exactly its allocated file; PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 5 | Squash equivalence: landed artifact vs branch tip | branch ref for the row absent in clone (`git rev-parse --verify refs/remotes/origin/burst/t_2612120128241e591c` exit 128; `git branch -a --list '*2612120128241e591c*'` empty; `git ls-remote origin '*2612120128241e591c*'` empty, run 2026-12-12) | M (ref checks) + NIC (branch sha) | Artifact equivalence PASS: the commit is an ancestor of HEAD `a6c08562fa2b` and of `main`, and `git diff 9be0535ec56a HEAD -- studies/overlap-second-landing-1212.md` is empty (exit 0), so the file on HEAD is byte-identical to the landed commit's file | Branch-sha equivalence: with no branch ref surviving, no branch tip exists here to patch-compare against the squash |
| 6 | Hub LANDED flip for the subject row | 2026-12-12T02:13:20Z | B (brief allocation) | Wave position (row 8); commit->LANDED lag = 198 s (D, M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | FIX rounds on the subject row (first-try vs FIX) | no FIX note in clone; exactly 1 commit in `git log --all` names this row id in its subject | M (git enumeration) + NIC (hub FIX notes) | No FIX-round artifact exists in-tree; the landing is a single-commit landing | First-try: a FIX answered by a re-READY on the same single lander-visible head would leave exactly this trace. First-try is unprovable from the clone, and is not claimed |
| 8 | Wave position among the enumerated flips | 13th of 24 enumerated, +31 s from wave start 2026-12-12T02:12:49Z (git42, brief), -27 s to wave end 2026-12-12T02:13:47Z (git32, brief); prev enumerated flip git18 at 02:13:17Z (+3 s, D), next git17 at 02:13:22Z (+2 s, D) | B + (D) | Mid-wave position; span of the 24 enumerated seconds is 58 s, median gap 2 s, min 2 s, max 5 s (D) | Position out of 25: the brief states 25 rows landed zeroing 24 seats, but the allocation enumerates 24 done seconds, so "13 of 24 enumerated" is the honest form |
| 9 | Commit->LANDED lag distribution, whole enumerated wave | 24 rows, 1 landed commit each naming its row (M); lags 197-212 s, median 199 s, mean 203.9 s (D, M+B); subject 198 s | M + B + (D) | The subject's 198 s is typical, 1 s under the wave median — a lander-drain cadence, not a subject anomaly | READY->LANDED latency for any row (READY seconds are NIC, row 3) |
| 10 | Context at probe freeze (not this study's freeze) | leader probe 2026-12-12T02:24:04Z, 644 s after the subject flip (D): OPEN=0 for each zeroed seat; 30 READY rows still await verdicts; 7 HELP-blocked seats are separate rows (brief); git15's PAUSED/FIX rows are separate and untouched here | B | Why refill rows (fill24, cycle124, incl. this row, filed 2026-12-12T02:24:45Z by row-id encoding, D) exist at all | That these counts still held at the study freeze 2026-12-12T02:57:21Z; they are cited at probe freeze only |
| 11 | `tools/test_study_door.py` (FIRST-GO's named check) | absent: `tools/` holds only `study_freshness_check.py` | M (measured 2026-12-12) | The 5-part STUDY note above rides in this file per fleet precedent | That the named door passes — it is not claimed to |

Read strictly: rows 4-5 give PASS-ID plus artifact equivalence for
the subject. Rows 2, 3 and the hub-FIX leg of row 7 are the lander's
gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in
this clone. Row 6 is the only landing-second evidence and it is tier
B. Row 9's 198 s is a commit->LANDED lag (M+B); it is not a
READY->LANDED latency and must not be relabelled as one. Any sentence
of the form "READY at HH:MM:SS, LANDED 198 s later" for this row
would invent a READY timestamp; this study does not write one.

Latency summary (each leg named, never pooled): filing->commit
2498 s (D); commit->LANDED 198 s (D, M+B); filing->LANDED 2696 s
(D). Claim->READY, READY->LANDED and any FIX->re-READY legs are NIC
in this clone (rows 2, 3, 7) and are reported as missing legs, not as
zero.

## Findings

1. **Artifact first, hub flip second, tight join.** Landed commit
   2026-12-12T02:10:02Z (M, row 4), hub LANDED 2026-12-12T02:13:20Z
   (B, row 6): +198 s (D). The subject sits 1 s under the enumerated
   wave median lag (199 s, row 9) — the join is the wave's normal
   lander drain (all 24 lags 197-212 s), so neither an unusually fast
   nor an unusually slow landing hides in this row.
2. **The legs that carry the audit are exactly the legs the clone
   cannot see.** Claim/SEEN seconds, READY at/by/sha, and any FIX
   note are NIC (rows 2, 3, 7) because hub notes are not committed
   and the row's branch ref does not survive (row 5). What survives
   is stronger than a note quote in one respect — the landed commit
   itself, ancestor-verified against HEAD — and weaker in another:
   no READY->LANDED latency or first-try verdict can be computed
   from it. Both halves must be printed, or the PASS-ID silently
   upgrades into a gate PASS it never was.
3. **Squash equivalence splits into a proved half and an honest
   NIC.** Proved (M): the squash on `main` adds exactly the subject
   file and that file is unchanged at HEAD (empty diff, row 5).
   NIC: the branch tip the READY named. "LANDED shas are the lander's
   note text — verify squash equivalence yourself" (brief) therefore
   resolves here as PASS-ARTIFACT / branch-sha-NIC, and any future
   wave study quoting a LANDED sha from a note should print the same
   split instead of a bare PASS.
4. **First-try is unprovable here; single-commit is the visible
   fact.** Exactly one commit names the row and no FIX artifact
   exists in-tree (row 7), but a FIX answered before a single
   re-READY would leave the identical trace (K05,
   `burst/KIT_PREAMBLE.txt:23`). Contrast the brief's round-2 seats
   git14/git41, whose FIX->re-READY chains are brief-stated for
   those rows only: their rounds do not transfer to this row in
   either direction. The honest verdict is "no FIX leg visible in
   clone; rounds NIC", never "first-try PASS".
5. **Position is evidence only over the enumerated denominator.**
   13th of 24 enumerated (row 8), median gap 2 s in a 58 s span:
   mid-wave, unremarkable, internally consistent with the brief's
   boundary claims (git42 first enumerated, git32 last flip of the
   wave, tier B). The 25th landed row is not enumerated in the
   allocation, so "13 of 25" would invent a denominator.
6. **Zeroing is refilled seat-by-seat, and history survives in git.**
   The subject row was itself a fill8 refill after the 01:27Z wave
   zeroed git45 (predecessor, `studies/overlap-second-landing-1212.md:172-178`);
   the 02:13Z wave zeroed the seat again (probe brief, row 10) and
   this fill24 row refilled it. Through both zeroings the seat's
   landed history remained countable in git subjects by row id —
   the predecessor's winner, confirmed a third time on this seat.

## Ranked conclusion (first = do first)

1. **DO THIS FIRST — capture the lander-visible proof at flip time,
   row-id keyed:** newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, branch head sha, LANDED sha/at — written where
   it survives the branch. This wave is the third consecutive proof
   of the cost: for the subject row on 2026-12-12 every gate leg is
   NIC forever from clone evidence (rows 2, 3, 7), and only the
   landed commit survives to be audited.
2. **Report each leg separately; never pool legs and never relabel
   commit->LANDED as READY->LANDED.** This row: filing->commit
   2498 s, commit->LANDED 198 s (wave median 199 s), filing->LANDED
   2696 s (D), with claim/READY/FIX legs printed as NIC. A pooled
   or relabelled number would indict or acquit the wrong stage.
3. **Grade every landing in separate totals:** git identity
   (PASS-ID, M), artifact/squash equivalence (PASS-ARTIFACT, M;
   branch-sha equivalence NIC, row 5), gate legs (B/NIC), strict
   evidence==LANDED (NIC in clone). Never merge them into one
   "verified".
4. **Enumerate the whole wave before ranking positions.** Publish
   all 25 done seconds (or state the enumerated subset): here
   "13 of 24 enumerated, median gap 2 s, span 58 s" (row 8) is the
   strongest honest position sentence until the 25th second is
   named.
5. **Count seat history by distinct row id in git subjects, with
   freeze stamps.** Landed history survived two zeroings of this
   seat (Finding 6); hub claim totals cannot be reconstructed from
   this clone and must stay labelled bounds (predecessor rule,
   `studies/overlap-second-landing-1212.md:203-208`).

First executable step (no build needed for this row): at the next
flip wave, the lander appends one row-id-keyed line per landing —
`row, READY branch/sha/at/by, SEEN at, FIX-check, head sha, LANDED
sha/at` — to a committed wave manifest, so the next audit reads legs
row 2/3/7 directly instead of reconstructing them as NIC.

## Risks and open questions

- The LANDED second 2026-12-12T02:13:20Z is brief-stated (row 6,
  tier B); no in-tree carrier tabulates it independently. This
  study's 198 s join inherits that label.
- READY->LANDED latency and first-try vs FIX-rounds for the subject
  row are NIC (rows 3, 7). Any fleet rate built on READY seconds
  needs the hub export or the manifest in ranked item 1; this clone
  supplies bounds only.
- Branch-sha squash equivalence is NIC (row 5): the branch ref is
  gone from this clone. Artifact equivalence is proved; if a future
  clone retains the branch, the comparison should be rerun and the
  verdict upgraded or refuted then.
- The 25th landed row of the wave is unenumerated in the allocation
  (row 8); wave-position fractions use the 24 enumerated seconds.
- Context counts (30 READY awaiting verdicts, 7 HELP-blocked, row
  10) are frozen at the brief probe 2026-12-12T02:24:04Z and may
  have moved by the study freeze; they drive no finding beyond
  Finding 6.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | tool: subject study `studies/overlap-second-landing-1212.md` (git45, row t_2612120128241e591c itself; landed commit 9be0535ec56a) — claim bound E8, scored counting winner | 2026-12-12 | tool (within 60d); rows 10, Findings 6, ranked 5 |
| S2 | tool: this round's git replay at HEAD a6c08562fa2b (subject commit resolve/ancestor/diff-tree/empty-diff vs HEAD; branch-ref absence checks; 24-row commit mapping and lag arithmetic) | 2026-12-12 | tool (within 60d); rows 4, 5, 7, 9 |
| S3 | tool: brief for row t_261212022445aec881 (hub tier B: 24 enumerated LANDED seconds incl. subject 2026-12-12T02:13:20Z, 25 landed zeroing 24 seats, probe 2026-12-12T02:24:04Z, 30 READY, 7 HELP-blocked) | 2026-12-12 | tool (within 60d); rows 6, 8, 10 |
| S4 | tool: `superleader/land_gate.py` (decide() proof set: READY/SEEN/FIX/sha-prefix legs, lines 43-67, 110-159) | 2026-12-09 | tool (within 60d); rows 2, 3, Prior 3 |
| S5 | method: `burst/KIT_PREAMBLE.txt` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y); row 7, Finding 4 |
| S6 | method: row-id filing-time encoding, first 12 digits YYMMDDHHMMSS UTC (`tests/test_fill23_claim_to_land_1210.py:147-149`) | 2026-12-10 | method (within 2y); row 1 |
| S7 | tool: `studies/git37-wave25-landing-1212.md` (wave-landing form: M/B/NIC tiers, enumerated-subset positions, gate-leg grading) | 2026-12-12 | tool (within 60d); Prior 2, Findings 3/5 |
| S8 | tool: `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S4, S7-S8 are within 60 days of
2026-12-12, method sources S5-S6 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp.

## FILES

studies/git45-wave25-landing-1212.md (new)

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave25-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git45-wave25-landing-1212.md`
exit 0; `python3 -m pytest -q` full suite green; `git status` shows
only this studies file added by this row.
