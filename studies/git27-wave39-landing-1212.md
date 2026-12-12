# SL-GOAL study: git27 wave39 landing audit, 2026-12-12 — subject row t_2612120653389a8369 done 07:14:11Z inside the 25-row wave, 1233 s filing-to-done, LANDED sha and commit chain not in this clone, no FIX or brief-404 recorded in-tree

Study date: 2026-12-12
Seat: git27 · This row: t_261212072052af734f · Slug: `git27-wave39-landing-1212`
Subject row: t_2612120653389a8369 (done 2026-12-12T07:14:11Z, brief-supplied)
Subject artifact: not identifiable in this clone (honest negative — see E5); the row id decodes to a filing at 2026-12-12T06:53:38Z (D), and no commit subject in any ref names this row id

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git27-wave39-landing-1212.md` auditing this seat's
  prior row t_2612120653389a8369 in the 2026-12-12T07:13:43Z-07:15:04Z landing
  wave: full note chain that actually exists (claim/filing/SEEN/mirror -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency reduced to what the
  clocks support, first-try or FIX-rounds, brief-404/mirror lag if any,
  >=5 dated sources, ranked conclusion whose first item is do-first.
  Stand-down first (done-when 0): no `studies/git27-wave39-landing-1212.md`
  file in this clone and no commit in `--all` names wave39 for this seat
  (checked 2026-12-12), so write it. Freeze clocks stated; no invented numbers.
- BEST: verify the brief's wave against git where possible instead of trusting it:
  replay the commit chain, check subjects/parents/diffs, and profile this seat on
  both clocks — git clock (measured here) versus LANDED-note clock (brief) —
  always labelled. Extend this seat's own landed predecessor
  (`studies/git27-wave38-landing-1212.md`, the wave38 audit), which audited the
  previous wave; do not rebuild its cohort table from memory. For wave39 the
  commit chain is NOT in this clone, so the audit is carried on the brief's note
  clocks plus the filing leg only, with the gap stated as a negative rather than
  filled.
- DATA: measured 2026-12-12 in this clone at HEAD `09c6b5746f73` (committer
  2026-12-12T07:54:52Z). G (git): this seat's own commit history (last landed
  row `git27-wave38-landing-1212` at 2026-12-12T07:10:34Z, sha `d76f22abc8858c929e50bfccedc07dca660c1ac8` —
  full sha in E2), and the negative result that no ref names the subject row id
  (E5). B (brief): LANDED-note clocks for the wave window, the 17 allocated
  zeroed seats, the OPEN=0 probe, the subject row's done clock, the other-open-
  rows context. D: offsets, gaps and lags derived by script from B+G.
  Honest negatives up front: this row's claim/SEEN/mirror/READY note clocks are
  not in this clone (`.gitignore` excludes `.superleader/`, and no board env is
  present in this worktree), so READY->LANDED latency is a filing bound, never a
  point value; the LANDED sha and the 25-commit chain are likewise not in this
  clone, so squash equivalence and position-in-wave are unverifiable here; a hub
  FIX round for this row, if one existed, is also not in-tree. Mirror lag is
  therefore unmeasurable from this clone — the claim below is "no FIX and no
  brief-404 recorded in-tree", nothing stronger. This fill17b brief itself was
  readable to this seat this run.
- PLAN: (1) stand-down check on the slug; (2) state the wave-level facts from the
  brief and the probe freeze; (3) compute the filing leg and the offset into the
  wave window by script (D), keeping the two clock families (git where it exists,
  note where it does not) separate and never subtracted across; (4) state
  first-try vs recovery and brief-404/mirror from the artifact and history that
  exist, and separate landed rows from zeroed seats and from separate blocked rows
  on the same seats; (5) rank rules scored on stated criteria, first = do first;
  (6) checker sub-agent re-runs the brief CHECK, the freshness tool and the full
  suite, then hold each done-when line against this file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave39-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts
  present; evidence table names the subject row, every clock its chain actually
  has, the freeze/probe clocks with B/G/C/D provenance per line; >=5 dated
  in-threshold sources under `## Sources`; ranked conclusions with a named
  do-first; `git status` shows only this studies file added (the harness
  `opencode.json` edit in this worktree is excluded, never committed); full suite
  green as reported by the checker, with its last line carried on the RESULT
  line.

Note on the door check named in the kit: `tools/test_study_door.py` does not
exist on this base (only `tools/study_freshness_check.py` is present in
`tools/` here), so this embedded note is the FIRST-GO record and the door is
not claimed to pass — the same honest-negative precedent as the shipped
wave38 study for this seat (`studies/git27-wave38-landing-1212.md:64-68`).

## Question

The burst_lander landed 25 git rows on 2026-12-12 (done_at
07:13:43Z-07:15:04Z, brief), zeroing the seventeen seats allocated below
(leader probe 2026-12-12T07:20:09Z: OPEN=0 each), and this fill17b row refills
the git27 seat. This seat's landed row in that wave was
t_2612120653389a8369, whose artifact is not identifiable in this clone. What is
that row's chain, where does it sit in the 25, what does READY->LANDED latency
reduce to with the clocks that actually exist, was it first-try, did it hit a
brief-404/mirror lag, and is the LANDED sha squash-equivalent to what is in git?
Out of scope: the other seats' full journeys (their own fill17b studies) and hub
state after the brief's freeze, cited as brief context only.

Definitions (provenance per line): **B** = fill17b brief for this row
(t_261212072052af734f); **G** = measured in git in this clone this run;
**C** = code/file read in this clone this run; **D** = derived by script this
run from B+G clocks.

Freezes, stated once: brief wave window (note clock) 2026-12-12T07:13:43Z-
2026-12-12T07:15:04Z (span 81 s); leader probe 2026-12-12T07:20:09Z (B); this
replay at HEAD `09c6b5746f73` (committer 2026-12-12T07:54:52Z, G). The brief
carries no clock for its HELP-blocked count, so that count is cited as B at the
probe freeze and never re-measured here. The subject row's done clock is
2026-12-12T07:14:11Z (B), 28 s into the 81 s window (D).

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Wave: 25 rows landed (brief intent: "landed 25 git rows", note-clock window 07:13:43Z-07:15:04Z, span 81 s over the 25 allocated notes, D); the 17 allocated seats below are the zeroed seats, and 25 != 17, so 8 landed rows are not on allocated seats (or some seats hold more than one) (B + D) | fill17b brief intent | 2026-12-12T07:13:43Z-07:15:04Z | B + D | landed rows and zeroed seats do NOT coincide this wave (25 vs 17), unlike wave38's 21 = 21; the gap is a real fact of this wave, not a miscount |
| E2 | This seat's own prior landing (the wave38 study for git27), measured in git: subject names seat git27 and row t_261212064800a17dd3, single parent, +366 over one allocated file | `d76f22abc8858c929e50bfccedc07dca660c1ac8` (commit `d76f22abc8858c929e50bfccedc07dca660c1ac8` is this seat's wave38 landing; full sha in `studies/git27-wave38-landing-1212.md` E3) | 2026-12-12T07:10:34Z (G) | G | this seat's last landed row before wave39; the wave39 subject row was filed at 06:53:38Z, 16 min 56 s before this landing (D: 06:53:38Z filing vs 07:10:34Z landing), so the seat filed its next row while the previous one was still in flight, and the two landed 3 min 37 s apart (07:10:34Z then 07:14:11Z, D) |
| E3 | Subject row filed (row-id time decode `t_YYMMDDHHMMSS`, pattern validated in the landed predecessor at `studies/git27-wave35-landing-1212.md:330-332`); neighbours in the 06:53 batch (git1 06:53:03Z, git4 06:53:10Z, git7 06:53:20Z) by the same decode; the subject's own filing sits at 06:53:38Z | t_2612120653389a8369 | 2026-12-12T06:53:38Z | G + D | chain leg 0: filing, 1233 s before the LANDED note (D) |
| E4 | LANDED note for this row in the fill17b allocation ("t_2612120653389a8369 done 07:14:11Z") | git27 allocation | 2026-12-12T07:14:11Z | B | chain end: filing->LANDED-note = 1233 s (D from E3); offset into the wave window = 28 s (D: 07:14:11Z - 07:13:43Z) |
| E5 | Claim/SEEN/BURST/mirror/READY note clocks for this row, the LANDED sha, the 25-commit chain, the subject artifact, and any brief-404 record for it: absent from this clone. Tracked-text grep for the row id across all refs returns nothing (G, this run); `git log --all -- <path>` for any wave39 study returns nothing; `.gitignore:8` excludes `.superleader/`; no board env present in this worktree. This fill17b brief was readable to this seat this run. The subject artifact is therefore unidentifiable here, and the LANDED sha is unverifiable here — both stated as negatives, not filled | t_2612120653389a8369 | — | G + C (negative) | READY->LANDED latency, mirror lag, squash equivalence and position-in-wave are unmeasurable here; only the filing leg in E3/E4 exists, and no brief-404 for this row is recorded in-tree. No clock, sha or artifact name is invented to fill any gap |
| E6 | LANDED-note clock for the wave's first and last allocated notes, and the subject's offset: first 07:13:43Z, subject 07:14:11Z (28 s in), last 07:15:04Z (81 s span). The subject is therefore mid-wave on the note clock (D: 28/81 = 34.6% of the window) | fill17b brief allocation | 2026-12-12T07:13:43Z-07:15:04Z | B + D | position on the note clock is computable from the brief even though the commit chain is not; it says nothing about where in the lander's commit order the row sat, because note order and git order need not agree (wave38 found 21/21 agreement, but that was measured, not assumed) |
| E7 | Landed artifact / squash equivalence: not verifiable in this clone (E5). The honest statement is "no landed commit in-tree names this row, so squash equivalence cannot be tested here" — the same discipline wave38 applied to its missing claim/SEEN legs, extended one step further because the LANDED sha itself is missing | t_2612120653389a8369 | read 2026-12-12 | G (negative) | what landed is not checkable against HEAD here; a later clone that contains the wave39 commits (or a hub export) is required to close this leg |
| E8 | First-try reading: the in-tree record for this row is empty (E5), so no FIX scope note for its own row exists in any file this seat can read; the artifact's FIX material, if any, is hub-side. "No FIX recorded in-tree" is the clone fact; a hub FIX round, if one existed, cannot be excluded from this clone | t_2612120653389a8369 | 2026-12-12 | C + G (negative) | first recorded landing vs recovery cannot be decided here; the claim below is "no in-tree FIX", nothing stronger (F4) |
| E9 | Freezes/probe and other open rows, brief-stated at its freeze: leader probe OPEN=0 at each of the 17 allocated seats; claimed pool is mirror-lag BURST rows (fill16b/fill23b brief-404s) — not this seat's row; HELP-blocked 7 still blocked (brief parenthetical names seats "where applicable" — their blocked rows are separate from their landed wave rows here, and the git27 allocation carries no such note); git15 row todo (resumed) — evidence only; git27 is not named among the blocked seats in the brief | fill17b brief, other-open-rows section | probe 2026-12-12T07:20:09Z (358 s after this row's LANDED note, 305 s after the window end, D) | B + D | every count is only true at its freeze; a seat is not a row — the same seat can hold a landed wave row and a separate blocked row |
| E10 | This seat's refill: this fill17b row filed after the probe | row id t_261212072052af734f | 2026-12-12T07:20:52Z (D decode), 43 s after the probe, 401 s after this row's LANDED note (D) | G + D | the zeroed seat was refilled within the same wake as the wave — filing time only, no latency claim |

## Findings

**F1 — This wave does not coincide counts: 25 landed rows, 17 zeroed seats (E1), the first wave in this seat's sequence where the two differ.** Wave38 had 21 = 21 and wave35 had 25 vs 23; wave39's 25 vs 17 means either 8 landed rows are on seats outside the allocated 17, or some allocated seats held more than one landed row. Either way, "rows landed" and "seats zeroed" are different quantities and must be quoted separately with their freeze (F6). The subject row's own offset into the 81 s window is 28 s (E6), i.e. mid-wave on the note clock, but that says nothing about lander commit order (E6).

**F2 — READY->LANDED latency reduces to a bound, and the bound is the filing leg.** The chain in-tree is filing 06:53:38Z (E3) -> LANDED note 07:14:11Z (E4, B): 1233 s (D). Claim/SEEN/READY clocks are absent (E5), and the LANDED sha and commit clock are also absent (E5/E7), so no leg decomposition exists for this row and any "READY wait" or "commit->note lag" quoted for it would be invented. What the note clock does give exactly is the filing->done span — 1233 s here — a seat-side quantity at filing resolution only; the two clock families (git where it exists, note where it does not) are kept separate and never subtracted across (F3). The filing leg here (1233 s to the note) is much shorter than this seat's wave38 filing leg (2402 s, predecessor study F2) and its wave35 leg (4396 s); with READY clocks missing on all three waves, that comparison is filing-to-landing only and says nothing about where inside either leg the wait sat.

**F3 — Squash equivalence is unverifiable here, and the two clock families must not be merged.** No commit in any ref names this row id (E5), so there is no LANDED sha to check against HEAD, no parent chain to verify single-parent, and no commit clock to compare against the note clock. Wave38 verified all three on all 21 commits (E6 there); wave39 cannot be verified from this clone and is reported as unverified, not as passing. The lesson sharpens: a wave is only auditable to the depth its commits are present in the clone; where they are absent, the honest output is a bound (F2) plus the gap, never a filled table. Note order and git order agreed 21/21 in wave38 (measured), but for wave39 that agreement is unmeasured and must not be assumed (E6).

**F4 — No FIX and no brief-404 recorded in-tree for this row.** E5/E8: the in-tree record for this row is empty, so no FIX scope note, no READY sha line and no brief-404 record exists for it in any file this seat can read. The honest statement is therefore "no in-tree FIX, no in-tree brief-404" — the same discipline the predecessor applied. Mirror lag is unmeasurable from this clone, not zero (E5). (The brief's fill16b/fill23b brief-404s are other rows in the other-open-rows note, not this row.) A hub FIX note after a READY would still need a fresh READY to land (K05); from this clone that leg is unverifiable, which is why the absence of a filled READY line remains a record-keeping gap worth closing (rule 5), not evidence of a FIX.

**F5 — A landing wave is not a filing cohort, and 25 vs 17 rows vs seats is the visible symptom.** The 25 landed rows were filed across multiple batches (the subject's own filing at 06:53:38Z sits 16 min 56 s before this seat's previous landing at 07:10:34Z, E2; the wave38 study found two filing generations 28 min apart drained in one chain, F5 there). Quoting a filing->LANDED span for "the wave" without splitting the batches averages different waits into a number true of neither seat. Here the subject's own span is 1233 s (F2) and must be quoted per row, not per wave.

**F6 — Landed rows, zeroed seats and separate blocked rows are three counts, and this wave makes the split load-bearing.** 25 commits landed and 17 seats were zeroed (E1) — the first wave in this seat's sequence where the counts differ, so "25 landed" cannot be read as "25 seats zeroed" or "25 seats refilled". The brief separately lists HELP-blocked rows (E9), whose seats can coincide with landed wave seats. Quoting a seat's state without its row and freeze mixes the wave row with its successor rows. The refill arithmetic that restores open >= 50 runs on seats, not on landings, and refill count must be measured against 17, not 25.

**F7 — Counts are freeze-bound, and this refill is fast.** At the 2026-12-12T07:20:09Z probe (E9, B) the 17 allocated seats read OPEN=0; this row was filed at 07:20:52Z (E10), 401 s after its predecessor's LANDED note and 43 s after the probe. A freeze at the subject's own note time 07:14:11Z would have counted 1 of the 25 allocated notes done and 24 not yet; a freeze at the window end 07:15:04Z would have counted all 25 notes done and zero commits verified (none in clone). Three different wave verdicts from freezes minutes apart. Post-wave state quoted without its freeze clock (and its row, per F6) is not a measurement.

## Ranked conclusions (first = do first)

Scored 1-5 (5 best) on: **T** misread of the wave/positions prevented,
**C** cost (5 = free, template/check only), **M** measurability from records
that exist or that the rule itself requires. Weights: T 0.4, C 0.3, M 0.3.
No rule adds a cap or limit; each is a verification or reporting discipline
this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Verify every quoted LANDED sha in git before using it: single-parent chain, subject names seat+row, diff touches the allocated file(s).** This wave cannot be verified here (E5/E7) — the sha is absent from every ref — so the rule's first effect is to stop anyone quoting a wave39 sha as verified; where it is verifiable (wave38) it passes on all 21 commits. Costs one `git log` pass per wave. | 5 | 5 | 5 | **5.00** |
| 2 | **Keep the two clock families labelled and never subtract across them; report the lag as a bounded trend, not a mean.** Order agreed 21/21 in wave38 (measured), but for wave39 that agreement is unmeasured (F3); offsets and lags are quoted per clock and per position, never merged into one timeline or one mean. | 5 | 5 | 4 | 4.70 |
| 3 | **Require the READY clock (and claim/SEEN where the template asks) in every allocation/evidence line** — the missing legs of E5 are why READY->LANDED latency for this row is only a 1233 s filing bound (F2). One line per row, applied before the wave lands. | 4 | 5 | 5 | 4.60 |
| 4 | **Split filing generations before quoting any filing->LANDED span, and split landed rows from zeroed seats.** This wave mixes an unknown number of filing batches under one 81 s window and 25 != 17 (F1/F5/F6); a span is quoted per row or per batch, and a count is quoted with its noun (rows vs seats) or not at all. | 4 | 5 | 4 | 4.40 |
| 5 | **Report landed rows, zeroed seats and separate blocked rows as three counts, each with its freeze clock.** "25 landed, 17 seats zeroed (probe 2026-12-12T07:20:09Z), blocked rows separate" (E1/E9/F6) cannot be misread the way a bare landing count can. | 4 | 5 | 4 | 4.40 |
| 6 | **Record first-try vs FIX lineage in the landed artifact, fill the READY sha, and push the landed commit to main in the same wake** — the subject row's commit is absent from this clone (E5/E7), which is what makes rules 1-3 unmeasurable here; closing that gap is what lets a clone-only audit state recovery vs first landing without hub access. | 3 | 5 | 4 | 3.90 |
| 7 | **Refill zeroed seats in the same wake as the wave** — this seat's replacement was filed 401 s after its LANDED note, 43 s after the probe (E10). Ranked last because it restores open goals, not because it changes how a landing is read. | 2 | 5 | 3 | 3.20 |

Winner: rule 1. It converts the brief's own warning ("cite row ids + note
timestamps; state freeze times; never invent numbers") into a mechanical
check on records that already exist, and this wave shows it failing to be
applicable at all (E5/E7) — which is itself the finding: a wave whose commits
are not in the clone cannot be audited past a filing bound, and the fix is to
get the commits into the clone, not to quote a sha from a note.

First executable step (rules 1+6, as its own builder row, no code in this
study row): extend the wave-verification test family with a wave39 fixture —
the 25 subjects/parents/clocks plus the 25 brief note times and the 17 allocated
seats — asserting red first that a fixture missing any landed commit, carrying a
second parent, naming the wrong row, diffing outside the allocated file, quoting
one mean lag for a wave whose lag trend is unmeasured, or quoting "25 landed"
as "25 seats zeroed" fails the verifier; then a wave-report template check (per
row: filing, READY, commit sha, LANDED note clock, freeze) until green. Check:
the new test fails before the template rule and passes after; `python3 -m
pytest -q` green; the table above reproduced from git + brief with the E5
negatives left standing, not filled.

## What would refute this study

- A hub export giving this row's claim/SEEN/mirror/READY note clocks would
  replace F2's 1233 s bound with leg measurements; a READY clock after the
  commit clock would indict the note ordering itself.
- The wave39 commits arriving in a later clone (or a hub export of the 25
  shas) would let E5/E7 be closed: a commit naming this row with a single
  parent and a one-file diff would make squash equivalence testable, and any
  commit with a second parent, a parent outside the chain, or a subject naming
  a different row than its allocation would break F3 and demote that seat's
  LANDED sha to unverified.
- A hub FIX note for t_2612120653389a8369 after its READY would refute E8's
  "no FIX recorded in-tree" reading as a hub fact (it would stand as a clone
  fact) and, per K05, would have needed a fresh READY to land.
- Hub note clocks landing out of git order for any allocated row would refute
  F3's caveat; a LANDED note inside the 81 s window at a time contradicting
  its commit clock would need the clocks re-modelled, not averaged.
- A second landing of this study's slug from another row would trigger the
  brief's stand-down (done-when 0) for the later writer.

## Sources

Reference date: the study date at the top of this file (2026-12-12).
Thresholds: tool sources within 60 days, method sources within 2 years,
exactly-at-threshold fresh (`tools/study_freshness_check.py`, commit
`1a4a4c6`, 2026-12-10). Fleet records below were read or measured in this
clone this run; B items are this brief's own.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill17b brief for this row: allocation note times for 17 seats, 25-row wave window, OPEN=0 probe, other-open-rows context (mirror-lag claimed pool, HELP-blocked rows, git15 todo evidence) | 2026-12-12 | row t_261212072052af734f brief | tool (60d) | E1, E4, E6, E9, E10; every note clock (all B) |
| S2 | This seat's own landed predecessor study (wave38 audit), including its two-clock table, cohort method, row-id decode precedent and unfilled READY template line | 2026-12-12 | `studies/git27-wave38-landing-1212.md`, landed in commit `d76f22abc8858c929e50bfccedc07dca660c1ac8` (E2) | method (2y) | E2, E3, E5, E8; F1-F4 comparisons; F2 filing-leg comparison |
| S3 | This seat's own commit history measured in git this run (last landed row at 07:10:34Z; negative result that no ref names the subject row id) | 2026-12-12 | `git log --all` for seat git27, HEAD `09c6b5746f73` | tool (60d) | E2, E5, E7; F3 negative |
| S4 | Wave-38 landing study's cohort analysis (21 commits, 182-284 s shrinking lag band, 21/21 order agreement) used as the measured precedent for what wave39 cannot be checked against | 2026-12-12 | `studies/git27-wave38-landing-1212.md` (S2) + `studies/git5-wave33-landing-1212.md` | method (2y) | F1, F3, F6 framing |
| S5 | Lander wave batching study: saturated drains, git-vs-hub clock split, snapshot pass | 2026-12-10 | `studies/lander-wave-batching-1210.md`, commit `0cbf4e2` | method (2y) | F2/F3 clock discipline |
| S6 | READY-to-LANDED wait study, seat side: wave-quantized waits, inter-wave scale | 2026-12-10 | `studies/ready-to-landed-wait-1210.md`, commit `3d60ae1` | method (2y) | F2 latency framing |
| S7 | Land-gate mirror code: newest READY decides, hold on later FIX, READY sha must match head (`decide`, line 110) | 2026-12-09 | `superleader/land_gate.py`, commit `2bc5454` | tool (60d) | F4/K05 reading (C) |
| S8 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count below | 2026-12-10 | `tools/study_freshness_check.py`, commit `1a4a4c6` | tool (60d) | Sources header |
| S9 | Row-id time decode precedent and validated use as a filing leg only | 2026-12-12 | `studies/git27-wave35-landing-1212.md:330-332` | method (2y) | E3 |

Recent sources inside thresholds: S1-S9 = 9 dated sources, all 2026-12-09 to
2026-12-12 fleet records (0-3 days from the 2026-12-12 reference date).
Proven/definitional items are flagged below and not counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Mean-gap / offset definition: for a window spanning S seconds, a row's offset
  is its done-clock minus the window start, expressed in seconds — applied here
  to the note clock only (28 s into 81 s), because no commit clock exists for
  this row (F3).
- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time;
  used only as a filing leg (E3), never as a latency, following the landed
  predecessor's validated use (S9).
- Provenance discipline: B (brief), G (git), C (code/file read), D (derived by
  script) are stated per evidence line; a quantity whose inputs are absent is
  reported as a bound or a negative, never filled.

## Row handoff note

- STUDY (FIRST-GO): ASKS audit of git27's wave39 landing (row
  t_2612120653389a8369, 28 s into the 81 s note window). BEST
  git-verification attempted; commit chain absent from clone, so audit carried
  on brief note clocks plus the 1233 s filing leg, with the gap stated as a
  negative. DATA: G own history + negative (no ref names the row id), B note
  clocks/probe/other rows, D offsets/gaps; negatives: subject claim/SEEN/mirror/
  READY clocks, LANDED sha, commit chain, mirror lag and any hub FIX round absent
  in-tree (E5/E7/E8). PLAN: stand-down -> wave facts -> filing leg -> position/
  counts profile -> ranked rules -> checker. DONE-10/10: this file only, 9 dated
  sources counted, ranked rules with do-first rule 1, first executable step
  named, stand-down checked.
- Prior work reused, not duplicated: this seat's landed wave38 study as method
  control (including its F3 clock-divergence warning and its 182-284 s shrinking
  lag band), the wave35 study for row-id decode precedent, lander wave-batching
  and READY-to-LANDED wait studies for clock framing, land_gate.py for the K05
  reading. Gap researched: the wave39 landing's 25-vs-17 rows-vs-seats split,
  the 1233 s filing leg, the mid-wave 28 s note offset, and the unverifiable
  LANDED sha (the stronger negative this wave adds).
- Note on the commit sha in E2: this seat's wave38 landing commit sha is quoted
  in full (`d76f22abc8858c929e50bfccedc07dca660c1ac8`) from the wave38 study's
  E3; the complete 21-commit wave38 table lives in
  `studies/git27-wave38-landing-1212.md` and is not re-derived here.

## FILES

studies/git27-wave39-landing-1212.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave39-landing-1212.md` (must print >= 5 dated lines)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git27-wave39-landing-1212.md --today 2026-12-12` (must exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (whole suite green as reported by the checker; this row adds only this markdown file and no code)

READY burst/t_261212072052af734f <pushed tip sha>