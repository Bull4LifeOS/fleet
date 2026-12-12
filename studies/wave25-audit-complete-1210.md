# Wave-25 audit complete: the 02:16 wave tabulated 25/25, with the 8 unverified rows replayed

Slug: `wave25-audit-complete-1210` · Date: 2026-12-12 · Seat: git37 · Row: t_261212004848a8f008

FILES: studies/wave25-audit-complete-1210.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Complete the 02:16-wave proof audit from notes and tabulate 25/25.
  17/25 were verified by leader/checker samples (brief: cycle61; the fill23
  predecessor carrier says cycle58, the fill15 carrier says cycles55-61 — the
  count 17 agrees, the attribution window does not, and both are stated below
  rather than silently picked). Verify the remaining ~8 rows on three legs —
  evidence==LANDED, later FIX?, SEEN seconds — and give each a verdict that
  never upgrades weak evidence. Deliverable: this one file — evidence table
  with row ids + timestamps, >=5 dated sources, ranked conclusion
  (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The fill23 predecessor
  (`tests/test_wave_verification_sampling_1210.py`, git37, 2026-12-11) counted
  17/25 and proved coverage is not a pass rate; the fill15 successor
  (`tests/test_wave25_proof_completion_1210.py`, git37, 2026-12-11) named the 8
  rows the checker never proof-named and replayed their identity;
  `tests/test_evidence_sha_wave_audit_1210.py` (git17, 2026-12-11) settled
  which legs a clone can verify at all. This study adds only a fresh replay at
  a new HEAD (2026-12-12), a search of the extra carriers that mention the 8
  row ids for any later-FIX or SEEN second, and the corrected provenance for
  the missing-8 list (see the correction under Prior work).
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `bdd9f42ca9941f019d472c7411a7e6e1229017ff` (committer
  2026-12-11T19:52:59-05:00 = 2026-12-12T00:52:59Z). All 25 evidence SHAs
  resolve, are ancestors of HEAD, and carry subjects naming the same seat +
  row (replayed this round, not copied). Git window replayed: exactly 25
  commits 2026-12-11T02:11:44Z-2026-12-11T02:14:28Z (164 s); 0 commits in the
  brief's hub window 2026-12-11T02:16:38Z-02:17:44Z. The 17 verified labels and
  the ~2026-12-11T02:38Z sample snapshot are brief-stated (tier B). No board
  DB in clone (`.gitignore` excludes `.superleader/`), so per-row READY / FIX /
  SEEN note seconds are brief-stated or absent unless git verifies them.
- **PLAN:** (1) stand-down check — the allocated file is absent on this HEAD
  (verified before writing, 2026-12-12; brief CHECK red first: grep exit 2);
  (2) replay all 25 SHAs in git (resolve, ancestor, subject, files, committer
  UTC converted from -05:00); (3) grep the 8 missing row ids across the clone
  and classify every hit for a later-FIX or SEEN second; (4) tabulate 25/25
  with per-leg verdicts, never upgrading a tier-B negative; (5) ranked recipe.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave25-audit-complete-1210.md`
  >= 5) passes; 25/25 tabulated with all 8 formerly-unverified rows carrying
  evidence==LANDED, later-FIX and SEEN columns; `git status` shows only this
  studies file added by this row (the pre-existing harness `opencode.json`
  edit predates this row, is untouched, and is excluded from the commit);
  full suite green via `python3 -m pytest -q`.

## Question

"Verified 17/25" is a coverage count, not a quality verdict, and the 8 rows
outside the sample are where a false LANDED proof would hide. For each of
those 8: (a) is the cited evidence SHA the commit that landed — and in which
strict sense? (b) did a FIX note land after the READY, voiding it under K05
with no answering READY? (c) is there an exact SEEN second, or only an
aggregate range? This study answers all three from the clone as it stands on
2026-12-12, and says plainly where the clone cannot answer.

Freeze times, stated once: git wave window
2026-12-11T02:11:44Z-2026-12-11T02:14:28Z (25 commits, replayed 2026-12-12);
hub wave window 2026-12-11T02:16:38Z-02:17:44Z (66 s, brief-stated; 0 git
commits inside it); checker/leader sample snapshot ~2026-12-11T02:38Z
(brief-stated, tier B); this replay at HEAD `bdd9f42` on 2026-12-12, just
after the 2026-12-12T00:47Z fill19 census that allocated this row.

## Prior work read (named), with one correction to the brief

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `tests/test_wave_verification_sampling_1210.py` (git37 fill23, 2026-12-11) | 17/25 verified by cycle58 = leader 3 + checker 6+5+3 (lines 195-197); passes among the 17 not stated; exactly 25 commits 2026-12-11T02:11:44Z-02:14:28Z, 24/25 single-file, sole exception `459f4b39fbca`; identity of the brief's wave with the git window labelled candidate, not proven (M5) | It counted coverage. It never named the 8 unchecked rows and replayed no per-row evidence/FIX/SEEN |
| `tests/test_wave25_proof_completion_1210.py` (git37 fill15, 2026-12-11) | Names the 8 (Table B, lines 218-227), replays their identity at HEAD `901f85437aa49b5489a9922695b9b42cbd1a875d`, tabulates 25/25 as 17 verified + 8 identity-replayed | Dated 2026-12-11 at an older HEAD; its FIX/SEEN legs rest on brief tier B only. This study re-replays at 2026-12-12 HEAD and searches the additional carriers (below) |
| `tests/test_evidence_sha_wave_audit_1210.py` (git17, 2026-12-11) | Full-25 git table (lines 188-214); the strict evidence==LANDED and READY==LANDED legs are 0/25 verifiable in clone, 25/25 NOT-IN-CLONE, 0 mismatches observed (lines 228-252) | It rates the hub legs, not the per-row audit verdict the fill19 brief asks for |
| `studies/evidence-sha-discipline-1210.md` (2026-12-11) | The three-SHA definitions; cycle47's hub-side 21/21 evidence==LANDED is a different wave's sample, brief-stated | Reused here for definitions only |
| `studies/verify-gate-evidence-1210.md` (2026-12-10) | Close bar: independent CHECK, no later FIX | Sets the bar the 8 rows are measured against |

**Correction to the brief's premise (load-bearing):** the brief says to list
the missing ~8 "from ledger-facing record in your brief predecessor git37
fill23". The fill23 carrier never names them — it proves only the count
(17/25, 8 unchecked = 32%). The names come from the fill15 successor carrier
above, corroborated independently by the evidence-sha wave audit's full-25
table (2026-12-11). This study cites the fill15 carrier for the list and the
fill23 carrier for the count, and invents no provenance neither carrier has.

## Evidence table A — the 17 leader/checker-verified rows

Verified-by is brief-stated (tier B, cycles55-61 per fill15 / cycle58 per
fill23, snapshot ~2026-12-11T02:38Z). Identity below is git-measured this
round (tier M, 2026-12-12, HEAD `bdd9f42`): every SHA resolves, is an ancestor
of HEAD, and its subject names the same seat + row. Committer stamps carry
-05:00; UTC = +5 h.

| # | Seat | Row id (landed) | Evidence sha12 | Commit UTC (git, M) | Verified by (B) |
|---|---|---|---|---|---|
| 1 | git1 | t_26121100533762da9f | 098712920d54 | 2026-12-11T02:11:44Z | leader |
| 2 | git23 | t_261210235722debfb7 | 8ed4d395919d | 2026-12-11T02:11:48Z | checker |
| 3 | git26 | t_261210235726aca975 | e8622a15b071 | 2026-12-11T02:11:56Z | checker |
| 4 | git19 | t_261210235719e03a1c | d10433b57a03 | 2026-12-11T02:11:59Z | checker |
| 5 | git10 | t_26121023571320a0a4 | 66d6aa56cb1e | 2026-12-11T02:12:05Z | checker |
| 6 | git28 | t_26121023423301bba9 | 6ef1f6491498 | 2026-12-11T02:12:10Z | checker |
| 7 | git43 | t_26121023573332e780 | 7068e81b6ce4 | 2026-12-11T02:12:14Z | checker |
| 8 | git9 | t_26121100123236d260 | cf0df8408375 | 2026-12-11T02:12:19Z | checker |
| 9 | git12 | t_261210204713839228 | 5b8a9d22d2c0 | 2026-12-11T02:14:20Z | checker |
| 10 | git29 | t_261210235729104c0e | e2fc3aba9d22 | 2026-12-11T02:12:37Z | checker |
| 11 | git16 | t_261210235714ad9a57 | 9ddd5fa0a2d7 | 2026-12-11T02:12:43Z | checker |
| 12 | git17 | t_261210235716677163 | 3f7a3936dbd1 | 2026-12-11T02:13:03Z | checker |
| 13 | git5 | t_26121100123066e2da | 267a088a8a86 | 2026-12-11T02:13:15Z | leader |
| 14 | git41 | t_261210235731406ab7 | 2bd8709b1835 | 2026-12-11T02:13:54Z | checker |
| 15 | git18 | t_261210235717176898 | 3b2fb98c1b2d | 2026-12-11T02:14:02Z | checker |
| 16 | git50 | t_261210235736fb4ced | e5d93992bf9e | 2026-12-11T02:14:11Z | checker |
| 17 | git11 | t_261210234226c0ab92 | 866b2973cc55 | 2026-12-11T02:14:28Z | leader |

17 verified (leader 3 + checker 14). Pass/fail outcomes among the 17 are not
stated by any carrier — "verified" stays a coverage word in this study too.

## Evidence table B — the 8 rows no checker/leader sample proof-named

Identity replayed in git at HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff`
on 2026-12-12: each evidence SHA resolves, is an ancestor of HEAD, and its
subject names the same seat + row. The three brief legs, honestly graded:

- **evidence==LANDED (strict hub sense): NOT-IN-CLONE for all 8** — the hub
  note objects are not in this clone (0/25 verifiable wave-wide, 0 mismatches
  observed, per the git17 audit of 2026-12-11, re-confirmed by this round's
  replay: the landed commits are present, the evidence targets are not).
  PASS-ID below certifies identity of the landed commit only; it is not the
  strict hub equality, and this study never prints it as such.
- **Later FIX (K05): no per-row FIX second exists in the clone for any of the
  8.** Searched 2026-12-12: every file mentioning these row ids is the fill15
  carrier, the git17 evidence-sha audit, `tests/test_lander_batch_gaps_1210.py`,
  `tests/test_lander_id_order_1210.py`, `tests/test_yield_wave_02_1210.py`,
  `tests/test_hygiene_wave_fatigue_1210.py`, or the row's own landed study —
  all identity tables (seat, row, sha, commit time). No later-FIX note second
  for any of the 8 appears in any of them. "None stated" is a tier-B negative,
  not a pass; K05 is unassessable per row from clone evidence.
- **SEEN s: not stated per row for any of the 8.** No carrier carries an exact
  SEEN second for these rows, so no SEEN->LANDED wait is computed. Copying a
  wave aggregate onto a row would invent data.

| Seat | Row id (landed subject) | Evidence sha12 | Commit UTC (git, M) | Landed files (git, M) | evidence==LANDED | Later FIX (K05) | SEEN s | Verdict |
|---|---|---|---|---|---|---|---|---|
| git4 | t_261211001229f8497e | 0c54f60095eb | 2026-12-11T02:13:21Z | `studies/standing-ready-turnover-1210.md` | NOT-IN-CLONE (strict); PASS-ID | none stated (tier-B negative) | not stated | PASS-ID, PARTIAL-NOTE |
| git6 | t_261210212448e3be53 | a3102207e70b | 2026-12-11T02:13:42Z | `docs/next_rows/A-c12-exact-id-zero-price-check.md` | NOT-IN-CLONE (strict); PASS-ID | none stated (tier-B negative) | not stated | PASS-ID, PARTIAL-NOTE |
| git8 | t_261210212449535cdd | 459f4b39fbca | 2026-12-11T02:13:47Z | 2 files: `docs/next_rows/E-c6-finish-line-endpoint.md`, `docs/next_rows/F-c13-one-goal-one-source.md` | NOT-IN-CLONE (strict); PASS-ID | none stated (tier-B negative) | not stated | PASS-ID, PARTIAL-NOTE |
| git13 | t_261210204715af7f4a | 6287d94b2a83 | 2026-12-11T02:13:29Z | `studies/git13-ready-proof-quality-1210.md` | NOT-IN-CLONE (strict); PASS-ID | none stated (tier-B negative) | not stated | PASS-ID, PARTIAL-NOTE |
| git21 | t_261210211917e8f7f8 | 806e7d254089 | 2026-12-11T02:12:55Z | `studies/git21-round3-lessons-update-1210b.md` | NOT-IN-CLONE (strict); PASS-ID | none stated (tier-B negative) | not stated | PASS-ID, PARTIAL-NOTE |
| git31 | t_26121021194514c3be | e6405d3fd1a8 | 2026-12-11T02:13:35Z | `studies/git31-queue-claim-latency-follow-up-1210b.md` | NOT-IN-CLONE (strict); PASS-ID | none stated (tier-B negative) | not stated | PASS-ID, PARTIAL-NOTE |
| git33 | t_2612102047391a2fcf | 67f7987295c3 | 2026-12-11T02:12:28Z | `studies/git33-fill-13-outcome-lessons-1210.md` | NOT-IN-CLONE (strict); PASS-ID | none stated (tier-B negative) | not stated | PASS-ID, PARTIAL-NOTE |
| git39 | t_261210204754e8ce6e | 4d6c6856c278 | 2026-12-11T02:12:51Z | `studies/git39-walk-forward-pbo-refresh-1210.md` | NOT-IN-CLONE (strict); PASS-ID | none stated for this row (tier-B negative); the seat's later FIX-last belongs to a 05:18-wave row, a different row | not stated | PASS-ID, PARTIAL-NOTE |

8/8 identity PASS at 2026-12-12 HEAD. The git8 row is the wave's sole
two-file land (24/25 single-file, matching the fill23 census M3 of
2026-12-11) — a shape fact, confirmed again this round, not a defect.

## Tabulation 25/25

| Seat | Group | Verdict |
|---|---|---|
| git1 | A (leader) | verified-sample |
| git4 | B (replayed 2026-12-12) | PASS-ID, PARTIAL-NOTE |
| git5 | A (leader) | verified-sample |
| git6 | B (replayed 2026-12-12) | PASS-ID, PARTIAL-NOTE |
| git8 | B (replayed 2026-12-12) | PASS-ID, PARTIAL-NOTE |
| git9 | A (checker) | verified-sample |
| git10 | A (checker) | verified-sample |
| git11 | A (leader) | verified-sample |
| git12 | A (checker) | verified-sample |
| git13 | B (replayed 2026-12-12) | PASS-ID, PARTIAL-NOTE |
| git16 | A (checker) | verified-sample |
| git17 | A (checker) | verified-sample |
| git18 | A (checker) | verified-sample |
| git19 | A (checker) | verified-sample |
| git21 | B (replayed 2026-12-12) | PASS-ID, PARTIAL-NOTE |
| git23 | A (checker) | verified-sample |
| git26 | A (checker) | verified-sample |
| git28 | A (checker) | verified-sample |
| git29 | A (checker) | verified-sample |
| git31 | B (replayed 2026-12-12) | PASS-ID, PARTIAL-NOTE |
| git33 | B (replayed 2026-12-12) | PASS-ID, PARTIAL-NOTE |
| git39 | B (replayed 2026-12-12) | PASS-ID, PARTIAL-NOTE |
| git41 | A (checker) | verified-sample |
| git43 | A (checker) | verified-sample |
| git50 | A (checker) | verified-sample |

Count: 17 verified-sample + 8 identity-replayed = 25/25. No seat in both
groups. Three honest totals, never one: 25/25 landed-commit identity;
17/25 independent (leader/checker) proof; 0/25 strict evidence==LANDED
verifiable from the clone (25/25 NOT-IN-CLONE, 0 mismatches observed).

## Findings

1. **The 8 missing rows are found, named, and identity-clean — and that is
   all the clone can give.** 8/8 evidence SHAs resolve to landed commits on
   this HEAD naming the same seat + row (2026-12-12 replay). No wrong-SHA
   false proof hides in the unverified remainder in the identity leg.
2. **Strict evidence==LANDED is unprovable for the whole wave from the clone,
   the 17 included.** The hub evidence objects died with the burst branches;
   the git17 audit (2026-12-11) rates the leg 0/25 verifiable, and this
   round's search adds nothing hub-side. Any later claim "evidence==LANDED
   verified 25/25" from clone evidence alone would be manufactured. The
   cycle47 21/21 (2026-12-10) stands only because it was sampled hub-side
   while the objects lived.
3. **Later-FIX (K05) and exact SEEN remain open for the 8 — permanently, from
   clone evidence.** No carrier searched on 2026-12-12 carries a per-row FIX
   or SEEN second for them. The honest verdict is PARTIAL-NOTE, and the
   missing price is a hub-side note replay, not more git work.
4. **Coverage provenance was misstated in the brief and is corrected here:**
   fill23 counts 17/25 but names no missing row; the names are fill15's,
   corroborated by the git17 full-25 table. A reader who trusts the brief's
   pointer alone cannot reconstruct the 8. Cite the carrier that names them.
5. **Two clocks, never paired by wall clock.** Git commits sit at
   2026-12-11T02:11:44Z-02:14:28Z; the hub window is
   2026-12-11T02:16:38Z-02:17:44Z with 0 git commits inside it (replayed
   2026-12-12). Pair by row id (25/25 exact), never by timestamp proximity.

## Ranked conclusion (first = do first)

1. **Capture the three SHAs at land time, row-id keyed, before the branch
   dies** — landed SHA, READY/row SHA, evidence target. This wave proves the
   cost of skipping it: after landing, the strict evidence leg is 0/25
   verifiable forever (git17 audit, 2026-12-11), and no later study, however
   careful, can recover it.
2. **Replay identity in git for every row, then split by proof tier.**
   Resolve + ancestor + subject seat/row + landed files is seconds of work
   for 25 rows (done here for the 8 on 2026-12-12) and catches the
   wrong-SHA false-proof class outright. Report the three totals separately:
   identity 25/25, independent 17/25, strict-evidence 0/25 verifiable.
3. **Close K05 and SEEN hub-side, or keep the PARTIAL label.** A per-row note
   replay (last FIX second vs last READY second; exact SEEN second) is the
   only evidence that can upgrade the 8 from PASS-ID, PARTIAL-NOTE. Until
   then "no FIX mentioned" stays a tier-B negative — never printed as a pass.
4. **Name the unnamed in the note that counts them.** A coverage line like
   "17/25" must carry the unchecked row ids, or the next audit inherits a
   reconstruction problem (Finding 4) instead of a table.
5. **Pair by row id, freeze the clock you used.** State git-window and
   hub-window separately (here: 164 s git span vs 66 s hub span, 0 commits in
   the hub window) and never derive per-row waits from mixed clocks.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `tests/test_wave_verification_sampling_1210.py` (git37 fill23 predecessor: 17/25 count, coverage-vs-pass gap, 25-commit census) | 2026-12-11 | tool (within 60d) |
| S2 | `tests/test_wave25_proof_completion_1210.py` (git37 fill15: names the missing 8, first identity replay, 25/25 tabulation) | 2026-12-11 | tool (within 60d) |
| S3 | `tests/test_evidence_sha_wave_audit_1210.py` (git17: full-25 table; strict evidence leg 0/25 verifiable, NOT-IN-CLONE) | 2026-12-11 | tool (within 60d) |
| S4 | `studies/evidence-sha-discipline-1210.md` (three-SHA definitions; cycle47 21/21 hub sample, 2026-12-10 wave) | 2026-12-11 | tool (within 60d) |
| S5 | `studies/verify-gate-evidence-1210.md` (close bar: independent CHECK, no later FIX) | 2026-12-10 | tool (within 60d) |
| S6 | `tests/test_lander_batch_gaps_1210.py`, `tests/test_lander_id_order_1210.py`, `tests/test_yield_wave_02_1210.py`, `tests/test_hygiene_wave_fatigue_1210.py` (searched 2026-12-12 for later-FIX / SEEN seconds on the 8 row ids; hits are identity tables only) | 2026-12-11 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt` K05 (FIX after READY voids landability until a new READY answers it) | 2026-12-12 | method (within 2y) |
| S8 | This round's git replay at HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff` (resolve/ancestor/subject/files/committer UTC for all 25 SHAs; window census; hub-window count) | 2026-12-12 | tool, measured (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S8) | 2026-12-11 | tool (within 60d) |

9 dated sources; tool sources S1-S6, S8, S9 are within 60 days of 2026-12-12,
method source S7 within 2 years. Hub note seconds (READY/FIX/SEEN) are
brief-stated tier B wherever mentioned; nothing hub-side was re-measured in
this clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave25-audit-complete-1210.md`
must be >= 5; `git status` shows only this file added by this row.
