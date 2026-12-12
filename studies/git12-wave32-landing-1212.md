# git12 wave32 landing: the wave28 study landed at 04:27:39Z — fourth refill recursion, flip lag tightened to 149-161 s, probe leg grew

Row: t_2612120316244d1f68 (SL-GOAL study, git12, fill15 / cycle130 replacements). Slug: `git12-wave28-landing-1212`.
Study date: 2026-12-12. Seat: git12.
Just-landed row audited: t_2612120316244d1f68 (`studies/git12-wave28-landing-1212.md`), board done 2026-12-12T04:27:39Z.
This audit row: t_261212043045716596 (SL-GOAL study, git12, fill22 / cycle138 replacements). Slug: `git12-wave32-landing-1212`.

Date: 2026-12-12
Evidence freeze: 2026-12-12T04:56:20Z (git measured this session on HEAD f4ea304727ec; brief freezes below).
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before the
study date); method sources after 2024-12-12 (2 years); proven math flagged any age
and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: studies/git12-wave32-landing-1212.md (new; nothing else changed by this row)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree,
present before this row's first edit and not row work (precedent
`studies/git12-wave28-landing-1212.md:15-22`); it is neither committed nor
reverted here. Only this study file is added by this row. The 11 READY rows still
awaiting verdicts at the brief freeze (brief intent, labelled B below), the 16
claimed-stuck fill16 BURST brief-404 rows (mirror lag, brief intent — this row's
brief was readable, so no wait applied here), the git15 WORKFLOW-PATCH proof row
(fleet main 3adb381 per brief, evidence only), and the separate HELP-blocked rows
(git13/git28/git29 seats where applicable) are context only — not touched.

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study answering one question end to end: git12's own wave28 study
  `studies/git12-wave28-landing-1212.md` (row t_2612120316244d1f68) LANDED at
  board time 2026-12-12T04:27:39Z inside the 25-row burst_lander wave of
  04:26:47Z-04:27:41Z — audit its full chain (row id -> READY -> squash -> board
  LANDED flip), bound READY->LANDED latency on stated clocks, say whether the
  landing was first-try and whether any brief-404/mirror lag touched it on the
  available evidence, verify the squash equivalence myself, and rank the fleet
  lesson. Done-when: evidence table with row ids + timestamps + the LANDED
  (squash) sha; >=5 dated sources inside thresholds; a ranked conclusion with
  the first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave32-landing-1212.md` >= 5;
  freshness check exit 0; `git status` shows only this file added by this row.
  Stand-down (done-when 0): target file absent on this base and no `wave32`
  study in `studies/` (checked 2026-12-12 before any edit), so no sibling
  landing stands this row down.
- BEST: reuse-after-audit, then measure only the new wave. Read first (all in-tree):
  `studies/git12-wave28-landing-1212.md` (2026-12-12, this seat's wave28 study —
  owns the subject row's READY line, the two-clock lag method, and the 364 s
  squash->refill baseline);
  `studies/git12-wave27-landing-1212.md` (2026-12-12, owns the prior recursion
  legs); `studies/git29-wave30-landing-1212.md` (2026-12-12, latest wave-numbered
  audit form, stand-down paragraph precedent);
  `studies/fill19-fill27-landed-rate-1212.md` (2026-12-12, owns the two-clock
  git-vs-board lag method);
  `studies/lander-wave-batching-1210.md` (2026-12-11, owns wave batching and the
  git-vs-board clock shift);
  `studies/done-taxonomy-1210.md` (2026-12-11, owns LANDED-note semantics: the
  LANDED sha is the sha on main after landing, `LANDED.sha != READY.sha` normal);
  `studies/git48-lander-first-try-rate-1210.md` (2026-12-10, owns the first-try
  definition: a READY lands with no later FIX).
  `ls tools/` on this base shows only `study_freshness_check.py` (no
  `tools/test_study_door.py` in this checkout), so this 5-part note rides in this
  file per the predecessor precedent and no door pass is claimed.
- DATA: measured on this base (HEAD f4ea304727ec, branch
  burst/t_261212043045716596) at freeze 2026-12-12T04:56:20Z before any edit:
  target file absent; subject squash commit e3556857f259 present in-clone
  (committer 2026-12-12T04:24:58Z, stored 2026-12-11T23:24:58-05:00; subject names
  row t_2612120316244d1f68, 1 file, 342 insertions, parent 3035305c6ebf; md5 of
  `studies/git12-wave28-landing-1212.md` identical at the squash and at HEAD:
  3290bd23e60947a44faeed670b14900b both); all 22 allocated cohort squash subjects
  contain their brief row id (22/22, `git log` this session); the git window
  2026-12-12T04:15:00Z-04:35:00Z holds 25 commits on HEAD ancestry. Board LANDED
  times and the 2026-12-12T04:30:34Z probe are brief-relayed (label B) — no board
  file exists in this clone (`.superleader/` absent, per predecessor
  `studies/git12-wave28-landing-1212.md:66-67`). Row-id embedded times are
  decoded-from-id (label D: the id mint pattern `t_` + YYMMDDHHMMSS + hex suffix
  is hub-side, not in this clone, so D clocks are an inference cross-checked
  against G/B clocks, never the sole support for a finding). All deltas are
  stdlib `datetime` subtractions run this session.
- PLAN: (1) state the evidence boundary with clock labels G/B/D; (2) git12 chain
  evidence table; (3) 22-row allocated cohort table from git committer times vs
  brief board times (two-clock audit); (4) findings on latency bounds, first-try
  status, brief-404/mirror evidence, squash equivalence, wave shape, and the
  refill recursion; (5) ranked options for the fleet lesson, winner first;
  (6) checker sub-agent re-runs the brief CHECK, freshness and full suite;
  (7) hold each DONE-10/10 line against the file. No code is written on this row.
- DONE-10/10: file exists non-empty; brief CHECK count >= 5; >=5 dated sources
  inside thresholds (`python3 tools/study_freshness_check.py --today 2026-12-12`
  exit 0); git12 chain addressed end to end with the READY-object absence named;
  cohort two-clock lag measured over all 22 allocated rows; ranked recipe with a
  named winner first and a measurable check; branch diff vs base lists only this
  file (harness `opencode.json` edit excluded, see Scope note); full suite green
  with its last line on the row note.

## Question

The predecessor study (wave28) audited how git12's wave27 study landed in the
2026-12-12T03:13:52Z wave and ranked triggering refill filing on the squash
commit first (`studies/git12-wave28-landing-1212.md:243-252`). That wave28 study
then itself landed: row t_2612120316244d1f68, squash e3556857f259, board LANDED
2026-12-12T04:27:39Z (brief allocation for this seat), inside the 25-row wave
the burst_lander flushed between board times 2026-12-12T04:26:47Z (git32, first
flip) and 2026-12-12T04:27:41Z (git23, last flip) (brief allocation). At the
leader probe freeze **2026-12-12T04:30:34Z**, the twenty-two allocated seats
read OPEN=0 each (brief intent; this fill22 row is the refill).

The question, in one line: **by what chain did git12's wave28 study land in the
wave32 batch, what is its READY->LANDED latency on each clock, was it first-try
with no brief-404/mirror lag on the available evidence, and what does its
landing inside the wave that re-zeroed its own seat a fourth time rank first
for the fleet?**

Out of scope: the grounds of the still-blocked HELP rows, the 11 READY rows
awaiting verdicts at the brief freeze (cited as context only), the other 21
seats' individual chains (sibling fill22 studies own them), and the git15
WORKFLOW-PATCH proof row named in the brief (evidence only, not touched).

## Evidence boundary (read before the tables)

- **In-tree verifiable (label G):** squash commit e3556857f259 exists in this clone
  (`git show --stat`: 1 file, 342 insertions); its committer time
  2026-12-12T04:24:58Z (stored 2026-12-11T23:24:58-05:00); the file blob at
  e3556857f259 is md5-identical to HEAD (`3290bd23e60947a44faeed670b14900b` both);
  all 22 allocated cohort squash subjects name their row id; the subject file's
  own READY line (`studies/git12-wave28-landing-1212.md:336`).
- **Brief-relayed (label B):** every board LANDED-note time including git12's
  04:27:39Z; the 25-row wave span 04:26:47Z-04:27:41Z (54 s derived); the probe
  freeze 2026-12-12T04:30:34Z with OPEN=0 for the 22 allocated seats; the 11
  READY rows awaiting verdicts. No `.superleader/` board file exists in this
  clone, so no B clock is in-tree verifiable here.
- **Decoded from row id (label D):** t_2612120316244d1f68 reads 2026-12-12T03:16:24Z
  and this row t_261212043045716596 reads 2026-12-12T04:30:45Z under the visible
  YYMMDDHHMMSS pattern. The minting code is hub-side (not in this clone), so D
  clocks are labelled inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** the READY commit object
  0c8d8600a605c5783dc6a4308f9b391d98aaa19a named at
  `studies/git12-wave28-landing-1212.md:336` is not present in this clone
  (`git cat-file -t` on it: fatal, could not get object info), so the exact
  READY time and any branch-internal FIX round cannot be read here. An
  API-reported READY time of 2026-12-12T04:05:35Z was relayed to this session by
  the reader sub-agent (GitHub REST against the same repo); it is not in-clone
  verifiable and is used below only as a labelled cross-check, never as the sole
  support for a finding. SEEN/BURST/mirror notes for the landed row are likewise
  not in this clone, so brief-404/mirror lag for that row is assessed on the
  in-clone chain only (F3).

## Evidence table — git12 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E0 | Prior probe freeze: 15 seats OPEN=0, git12 included; fill15 row filed to restore capacity | 2026-12-12T03:16:09Z | 0 (freeze) | B: `studies/git12-wave28-landing-1212.md:141` |
| E1 | Landed row t_2612120316244d1f68 filed (id-stamped) | 2026-12-12T03:16:24Z | 15 s after E0 | D: row id; delta vs B freeze |
| E2 | READY note inside the landed file: `READY burst/t_2612120316244d1f68 0c8d8600a605…` | READY commit time unreadable in-clone (object absent); API-reported 2026-12-12T04:05:35Z (unverified here) | READY lies in (E1, E3) — bounded, not exact; API cross-check would give 1163 s to E3 | G-neg: `studies/git12-wave28-landing-1212.md:336`; `git cat-file` fatal |
| E3 | Squash commit e3556857f259 on main (HEAD ancestry): `SL-GOAL study git12-wave28-landing-1212 [fill15] (burst agent git12, row t_2612120316244d1f68)`, 1 file, 342 insertions | 2026-12-12T04:24:58Z | 4114 s (68.6 min) after E1 | G: `git show`/`git log` e3556857f259 this session |
| E4 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T04:27:39Z | 161 s after E3; 4275 s (71.3 min) after E1 | B: this row's brief, git12 allocation |
| E5 | Leader probe freeze: 22 allocated seats OPEN=0, git12 among them | 2026-12-12T04:30:34Z | 175 s after E4; 336 s after E3 | B: this row's brief intent |
| E6 | This fill22 row t_261212043045716596 filed (id-stamped) | 2026-12-12T04:30:45Z | 186 s after E4; 11 s after E5; 347 s after E3 | D: this row id; deltas vs B/G clocks |

Chain reading: E2 -> E3 is the READY->squash leg (exact READY instant unreadable
in-clone, E2); E3 -> E4 is the lander-commit-to-board-flip leg, 161 s for this
row; E4 -> E5 is the flip-to-probe leg, 175 s; E5 -> E6 is the probe-to-refill
leg, 11 s. No SEEN/BURST/mirror note for t_2612120316244d1f68 exists in this
clone, so the chain above is the complete in-clone chain; the missing middle
notes are named in the boundary, not reconstructed.

## Cohort table — the 22 allocated rows on two clocks (git G vs board B)

Git times are squash-committer times converted to UTC (`git log --format=%cI`
this session, window 2026-12-12T04:15:00Z-04:35:00Z); board times are the brief's
LANDED-note (done_at) times (B), sorted by board time ascending. Lag = board
minus git, derived per row. The same git window holds 25 commits in total (G);
the other 3 are outside this brief's 22-seat allocation and are counted in F5
but given no B clock here.

| # | Seat | Row id | Squash (G, UTC) | Board LANDED (B) | Lag s (derived) |
|---|---|---|---|---|---|
| 1 | git32 | t_261212034058a4668c | 2026-12-12T04:24:18Z | 2026-12-12T04:26:47Z | 149 |
| 2 | git28 | t_2612120340551d629f | 2026-12-12T04:24:20Z | 2026-12-12T04:26:49Z | 149 |
| 3 | git45 | t_261212031639b09eeb | 2026-12-12T04:24:23Z | 2026-12-12T04:26:52Z | 149 |
| 4 | git38 | t_261212034109382733 | 2026-12-12T04:24:25Z | 2026-12-12T04:26:54Z | 149 |
| 5 | git31 | t_261212032350e26cd6 | 2026-12-12T04:24:27Z | 2026-12-12T04:26:57Z | 150 |
| 6 | git39 | t_261212034110b27b45 | 2026-12-12T04:24:28Z | 2026-12-12T04:26:59Z | 151 |
| 7 | git13 | t_2612120340424554d2 | 2026-12-12T04:24:30Z | 2026-12-12T04:27:01Z | 151 |
| 8 | git43 | t_261212034114dec1d1 | 2026-12-12T04:24:31Z | 2026-12-12T04:27:03Z | 152 |
| 9 | git49 | t_261212034117ccb77c | 2026-12-12T04:24:33Z | 2026-12-12T04:27:07Z | 154 |
| 10 | git50 | t_2612120341191072d9 | 2026-12-12T04:24:35Z | 2026-12-12T04:27:09Z | 154 |
| 11 | git44 | t_26121203163756b585 | 2026-12-12T04:24:38Z | 2026-12-12T04:27:14Z | 156 |
| 12 | git26 | t_26121203405299e613 | 2026-12-12T04:24:43Z | 2026-12-12T04:27:20Z | 157 |
| 13 | git11 | t_26121203162220a405 | 2026-12-12T04:24:45Z | 2026-12-12T04:27:22Z | 157 |
| 14 | git40 | t_26121203411262ee7d | 2026-12-12T04:24:46Z | 2026-12-12T04:27:25Z | 159 |
| 15 | git30 | t_26121203405700a6ce | 2026-12-12T04:24:48Z | 2026-12-12T04:27:27Z | 159 |
| 16 | git27 | t_261212034054ccbf4f | 2026-12-12T04:24:50Z | 2026-12-12T04:27:29Z | 159 |
| 17 | git46 | t_26121203411518712e | 2026-12-12T04:24:52Z | 2026-12-12T04:27:31Z | 159 |
| 18 | git25 | t_261212034050ff8ec3 | 2026-12-12T04:24:53Z | 2026-12-12T04:27:33Z | 160 |
| 19 | git35 | t_2612120341036bbef7 | 2026-12-12T04:24:55Z | 2026-12-12T04:27:35Z | 160 |
| 20 | git29 | t_261212035155d89d48 | 2026-12-12T04:24:56Z | 2026-12-12T04:27:37Z | 161 |
| 21 | git12 | t_2612120316244d1f68 | 2026-12-12T04:24:58Z | 2026-12-12T04:27:39Z | 161 |
| 22 | git23 | t_261212034046e95c76 | 2026-12-12T04:25:00Z | 2026-12-12T04:27:41Z | 161 |

Git span over the 22 allocated rows: 42 s (04:24:18Z-04:25:00Z); board span:
54 s (04:26:47Z-04:27:41Z). Lag range 149-161 s, spread 12 s; git12's 161 s is
tied at the top of the band with git29 and git23 (the last three flips). The
lag rises monotonically-ish across the wave (149 s at the first flips to 161 s
at the last), i.e. board flips preserve squash order with a near-constant
offset — the same two-clocks-one-lander-pass reading as the predecessor, now
with a tighter band.

## Findings

- **F1 — READY->LANDED latency is bounded, not exact, for this row (fourth
  consecutive git12 wave).** The READY commit object 0c8d8600a605 is absent
  in-clone (E2), so the READY instant cannot be read here. What the clocks do
  support: READY->squash lies in (0, 4114 s] and READY->board-flip in
  (0, 4275 s], with filed->squash = 4114 s and filed->board = 4275 s
  (E1/E3/E4). The API-reported READY instant 2026-12-12T04:05:35Z (boundary,
  unverified in-clone) would give READY->squash = 1163 s and
  READY->board = 1324 s; it is recorded as a cross-check only. The exact
  point latency the brief asks for is therefore reported as a bound with the
  absent object named — the same honest form as the three predecessors.
- **F2 — the squash->board leg tightened and held its order.** Over the 22
  allocated rows the board flip trails the squash commit by 149-161 s (spread
  12 s, derived per row in the cohort table), vs the wave28 band of 201-234 s
  (spread 33 s; 201-217 s excluding the first flip,
  `studies/git12-wave28-landing-1212.md:180-183`). git12's leg is 161 s, tied
  at the band top. The band centre fell by roughly 52 s wave over wave; the
  spread fell from 33 s to 12 s. The git span (42 s) is now *narrower* than
  the board span (54 s) — the reverse of wave28 (102 s git / 71 s board) —
  consistent with squash commits landing in one tighter lander pass whose
  flips then fan out at flip time.
- **F3 — first-try on the available evidence; no brief-404/mirror lag in-clone.**
  The landed file carries a single READY line naming this row
  (`studies/git12-wave28-landing-1212.md:336`) and no FIX line naming this row
  anywhere in-clone (`git log --all --grep=t_2612120316244d1f68` returns exactly
  one commit, the squash e3556857f259). Under the first-try definition (a READY
  lands with no later FIX, `studies/git48-lander-first-try-rate-1210.md`), this
  landing counts first-try on in-clone + brief evidence. No brief-404 or mirror
  note for this row exists in-clone, and the row's chain (E1 filed -> E3 squash
  -> E4 flip) shows no gap that requires a mirror-lag explanation; the fill16
  brief-404 cohort named in this brief is a separate seat set, not this row.
  Caveat named, not hidden: a branch-internal FIX round before that READY, or a
  mirror delay that left no in-clone trace, cannot be excluded here because the
  READY object and the board notes are absent (E2, boundary).
- **F4 — squash equivalence verified for git12; cohort subjects 22/22.** The squash
  subject names row t_2612120316244d1f68 and seat git12, the stat is 1 file /
  342 insertions, and the blob md5 at squash and HEAD is identical
  (`3290bd23e60947a44faeed670b14900b`). That is the house equivalence form: the
  LANDED sha (e3556857f259, on main) differs from the READY sha (0c8d8600a605,
  on the branch) exactly as a squash landing requires. All 22 allocated cohort
  squash subjects contain their brief row id (22/22 measured); the full git
  window holds 25 commits, matching the brief's 25-row wave (B) — the 3
  non-allocated squashes are git-landed in-window and are not this brief's seats.
- **F5 — wave shape: 25 in 54 s on the board clock, 25 in the same 42 s git
  window for the allocated 22.** Board span 54 s for the brief's 25-row wave
  (04:26:47Z-04:27:41Z, B, derived from the allocation's first/last flips);
  git span 42 s for the 22 allocated squashes (04:24:18Z-04:25:00Z, G). Batch
  landing itself is not the bottleneck this cycle either: the measured losses
  are the 149-161 s commit->flip lag (F2) and the 175 s flip->probe leg (F6),
  both downstream of the squash.
- **F6 — the refill recursion repeated a fourth time; the probe leg grew back.**
  This is the fourth consecutive cycle in which git12's own study landed inside
  a wave that re-zeroed git12: fill19 study landed 2026-12-12T01:42:47Z -> refill
  filed 455 s later; fill21 study landed 2026-12-12T02:27:53Z -> refill filed
  418 s later; fill20/wave27 study landed 2026-12-12T03:13:52Z -> refill filed
  152 s later; fill15/wave28 study landed 2026-12-12T04:27:39Z -> this fill22
  row filed 186 s later (flip->probe 175 s at E5, probe->filing 11 s at E6).
  The flip->refill leg rose 152 s -> 186 s (+34 s) driven by the probe leg
  (137 s -> 175 s, +38 s) while the probe->filing leg stayed at one pass
  (15 s -> 11 s). Total squash->refill-row-filed for git12 this wave: 347 s
  (E3->E6), vs 364 s last wave — the 52 s tighter flip lag (F2) was mostly
  given back to the 38 s longer probe leg. Of the 347 s, the two downstream
  legs are now near-equal and both large: 161 s flip lag + 175 s probe leg.

## Ranked fleet lesson (first = do first)

1. **Trigger refill filing on the squash commit (G clock), in the lander pass
   itself — do this first.** The squash is in-clone verifiable the moment it
   lands (F4) and precedes the board flip by a measured 161 s for git12
   (149-161 s cohort band, F2). Filing the refill row at squash time removes
   all 347 s of the squash->refill span (F6): the 161 s flip lag, the 175 s
   probe leg, and the 11 s filing pass. This wave proves neither downstream
   leg is self-limiting: the flip lag tightened on its own (201-234 s ->
   149-161 s, F2) yet the probe leg grew back (137 s -> 175 s, F6), so waiting
   on either downstream signal leaves a ~160-175 s leg in place whichever
   improves. Only a squash-clock trigger removes both. Baseline to beat next
   wave: flip->refill 186 s and squash->refill 347 s for git12 (E3->E6).
2. **Fall back to triggering on the board LANDED note, never on the probe.** If
   a git-clock trigger is unavailable on the filing side, the LANDED note (B)
   still cuts the 175 s flip->probe leg (F6) — now the larger single leg —
   and keeps the 161 s lag as a known, measured cost. This ranks second only
   because option 1 removes strictly more of the measured span.
3. **Make the READY commit reachable (push the branch ref) so READY->LANDED is
   exact, not bounded.** F1's bound exists solely because the READY object
   0c8d8600a605 is absent in-clone, for the fourth consecutive git12 wave
   (wave27, wave28, and their predecessors named the same absence). One-push
   reachability converts every future wave's READY->LANDED latency from a
   (filed, squash) interval into a point measurement, and makes F3's first-try
   reading branch-verifiable instead of in-clone-only. This removes no latency;
   it removes the named ignorance — do it alongside option 1, not instead of it.
4. **Do not pre-file refill rows before the landing verdict.** Pre-filing could
   compress the 186 s leg toward zero, but at this freeze 11 READY rows still
   awaited verdicts (B, brief intent) — a pre-filed refill against an
   unverdicted landing risks duplicate seats chasing a row that may yet be FIXed
   back. The measured saving (<=186 s) does not pay for duplicate-seat cleanup
   risk on this evidence, and option 1 achieves the same compression without
   the verdict risk.
5. **Probe-cadence refill (status quo) — last.** It produced 455 s, then 418 s,
   then 152 s, then 186 s flip->refill legs across four waves (F6): the probe
   leg is not converging (137 s -> 175 s this wave). Keep it only as the safety
   net under options 1-2, never as the trigger.

Measurable check for the next wave (same clocks, same labels): squash->refill-row
filed for git12 drops from 347 s toward one filing pass under option 1, or
flip->refill drops from 186 s toward one filing pass under option 2;
READY->LANDED reports a point value (not a bound) under option 3; no seat is
filed twice under option 4's rejection. A squash->board lag outside the
149-161 s band, or a flip->refill leg still >=175 s (the current probe leg
alone), is reported as the trigger not landing, not hidden.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-12). Tool sources
are dated within 60 days; proven math above is flagged and excluded from this count.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: this row's fill22 brief — LANDED times for the 22 seats, 25-row wave, 04:30:34Z probe, verdict-pending READYs, fill16 mirror-lag context | 2026-12-12 | row t_261212043045716596 brief (hub, quoted in E4-E5 and the cohort table) | tool | Every B-labelled clock; the question itself |
| S2 | tool: predecessor wave28 study (this seat) — READY line, prior-wave chain, 364 s baseline, ranked winner | 2026-12-12 | `studies/git12-wave28-landing-1212.md:1-22,132-186,220-252,336` | tool | E0-E2; F2/F6 recursion; criteria reuse |
| S3 | tool: cohort squash commits on HEAD ancestry — committer times, subjects, stats, blob identity | 2026-12-12 | `git log`/`git show` e3556857f259 + 21 sibling shas (cohort table) | tool | E3; F2 two-clock lag; F4 equivalence |
| S4 | tool: wave27 study (this seat) — prior recursion legs 455 s / 418 s | 2026-12-12 | `studies/git12-wave27-landing-1212.md` | tool | F6 recursion legs |
| S5 | tool: wave30 landing audit (git29) — latest wave-numbered audit form, stand-down precedent | 2026-12-12 | `studies/git29-wave30-landing-1212.md` | tool | Form precedent (Scope note, stand-down) |
| S6 | tool: fill19/fill27 landed-rate study — two-clock git-vs-board lag method | 2026-12-12 | `studies/fill19-fill27-landed-rate-1212.md` | tool | Method for F2/cohort table |
| S7 | tool: lander wave batching study — batching rule and clock shift | 2026-12-11 | `studies/lander-wave-batching-1210.md` | tool | F2/F5 reading |
| S8 | tool: done-taxonomy study — LANDED-note semantics, squash sha normal case | 2026-12-11 | `studies/done-taxonomy-1210.md` | tool | F4 reading |
| S9 | tool: lander first-try-rate study — first-try definition | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | tool | F3 definition |

Dated sources inside thresholds: S1-S9 = 9 sources (S1-S6 dated 2026-12-12; S7-S8
2026-12-11; S9 2026-12-10). The API-reported READY instant in E2/F1 is relayed
evidence, not counted as a dated source here.

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave32-landing-1212.md` (must be >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git12-wave32-landing-1212.md` (exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only `studies/git12-wave32-landing-1212.md` added by this row (pre-existing harness `opencode.json` edit excluded, see Scope note)

## Row note (for row t_261212043045716596)

- Stand-down (done-when 0): checked 2026-12-12 on base f4ea304727ec — target
  file absent in `studies/`; no `wave32` slug in tree; no sibling landing
  stands this row down.
- Chain: id-filed 2026-12-12T03:16:24Z (D) -> READY 0c8d8600a605… (object absent
  in-clone, bounded filed<squash) -> squash e3556857f259 2026-12-12T04:24:58Z (G,
  4114 s after id) -> board flip 2026-12-12T04:27:39Z (B, lag 161 s) -> probe
  OPEN=0 2026-12-12T04:30:34Z (B) -> this refill row 2026-12-12T04:30:45Z (D).
- First-try: yes on in-clone + brief evidence (single READY line, no later FIX
  naming this row, no brief-404/mirror trace in-clone; branch-internal caveat
  named, F3).
- Squash equivalence: verified for git12 (subject + 1-file stat + md5-identical
  blob e3556857f259 vs HEAD); cohort subjects 22/22 name their row ids; git
  window holds 25 commits (F4).
- Winner: trigger refill filing on the squash commit in the lander pass (ranked
  lesson 1) — removes the full 347 s squash->refill span (161 s flip lag + 175 s
  probe leg + 11 s filing pass, F6); baseline to beat next wave: flip->refill
  186 s, squash->refill 347 s (F6).
- CHECK outputs (checker sub-agent run, 2026-12-12): brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave32-landing-1212.md` -> 85,
  exit 0; freshness -> `dated=13 oldest=2026-12-10 reference=2026-12-12`, exit 0,
  no STALE; `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed, exit 0
  (last line: `5069 passed, 4 skipped, 309 xfailed in 145.44s (0:02:25)`);
  adversarial spot-checks (e3556857f259 subject/time/stat, md5 equivalence,
  single grep hit, absent READY object, cohort lags 149-161 s over 22/22 rows)
  all match this file.

READY burst/t_261212043045716596 f8fcc50041f1fd79678fab27345a825621282f65
(The sha above is this study's first commit on the branch; this READY line lands
in the follow-up commit, the predecessor precedent.)

## FILES

studies/git12-wave32-landing-1212.md (new, this file only)
