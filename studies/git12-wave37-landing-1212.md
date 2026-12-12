# git12 wave37 landing: the wave35 study landed at 06:19:27Z — sixth refill recursion, flip lag widened to 274-493 s, squash->refill 598 s

Row audited (just-landed): t_261212054909f49213 (SL-GOAL study, git12, fill23 / cycle146 replacements), board done 2026-12-12T06:19:27Z. Slug: `git12-wave35-landing-1212`.
This audit row: t_261212062322ea712a (SL-GOAL study, git12, fill23b / cycle149 replacements). Slug: `git12-wave37-landing-1212`.
Study date: 2026-12-12. Seat: git12.

Date: 2026-12-12
Evidence freeze: 2026-12-12T07:09:58Z (git measured this session on HEAD 406e282, branch burst/t_261212062322ea712a; brief freezes labelled B).
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before the
study date); method sources after 2024-12-12 (2 years); proven math flagged any age
and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: studies/git12-wave37-landing-1212.md (new; nothing else changed by this row)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree,
present before this row's first edit and not row work (precedent
`studies/git12-wave35-landing-1212.md:15-18`); it is neither committed nor
reverted here. Only this study file is added by this row. The ~26 claimed git rows
remaining post-wave (brief: READY-no-verdict pre-wave snapshot, cited at the brief
freeze), the fill16b/fill5b claimed-stuck BURST brief-404 rows (mirror lag per
brief — this row's brief was readable, so no wait applied here; the audited row's
brief was likewise readable per its own scope note,
`studies/git12-wave35-landing-1212.md:20-24`), the git15 todo row re-offered with
FIX closed on main 3adb381 (brief, evidence only), and the 7 HELP-blocked rows
still blocked per brief (this allocation's git13 and git28 seats carry separate
blocked rows, noted here and not touched; no blocked row is named for git12) are
context only — not touched.

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study answering one question end to end: git12's own wave35 study
  `studies/git12-wave35-landing-1212.md` (row t_261212054909f49213) LANDED at
  board time 2026-12-12T06:19:27Z inside the burst_lander wave of
  2026-12-12T06:18:08Z-06:20:17Z allocated flips (brief) — audit its full chain
  (row id -> READY -> squash -> board LANDED flip), bound READY->LANDED latency
  on stated clocks, say whether the landing was first-try and whether any
  brief-404/mirror lag touched it on the available evidence, verify the squash
  equivalence myself, and rank the fleet lesson. Done-when: evidence table with
  row ids + timestamps + the LANDED (squash) sha; >=5 dated sources inside
  thresholds; a ranked conclusion with the first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave37-landing-1212.md` >= 5;
  freshness check exit 0; `git status` shows only this file added by this row.
  Stand-down (done-when 0): target file absent on this base, no `wave37` study in
  `studies/` (checked 2026-12-12 before any edit), so no sibling landing stands
  this row down.
- BEST: reuse-after-audit, then measure only the new wave. Read first (all in-tree):
  `studies/git12-wave35-landing-1212.md` (2026-12-12, this seat's wave35 study —
  owns the subject row's READY line, its brief-readable note, the two-clock lag
  method, and the 536 s squash->refill baseline);
  `studies/git12-wave32-landing-1212.md` (2026-12-12, owns the earlier recursion
  legs);
  `studies/fill19-fill27-landed-rate-1212.md` (2026-12-12, owns the two-clock
  git-vs-board lag method);
  `studies/lander-wave-batching-1210.md` (2026-12-11, owns wave batching and the
  git-vs-board clock shift);
  `studies/done-taxonomy-1210.md` (2026-12-11, owns LANDED-note semantics: the
  LANDED sha is the sha on main after landing, `LANDED.sha != READY.sha` normal);
  `studies/git48-lander-first-try-rate-1210.md` (2026-12-10, owns the first-try
  definition: a READY lands with no later FIX).
  `tools/` on this base holds `study_freshness_check.py` and no
  `tools/test_study_door.py`, so this 5-part note rides in this file per the
  predecessor precedent (`studies/git12-wave35-landing-1212.md:59-61`) and no door
  pass is claimed.
- DATA: measured on this base (HEAD 406e282, branch
  burst/t_261212062322ea712a) at freeze 2026-12-12T07:09:58Z before any edit:
  target file absent; subject squash commit eea772fd2bc4 present in-clone
  (committer 2026-12-12T01:13:24-05:00 = 06:13:24Z; subject names row
  t_261212054909f49213, 1 file, 376 insertions, parent 18fd2f15791c; md5 of
  `studies/git12-wave35-landing-1212.md` identical at the squash and at HEAD:
  `96164cbfbe389126d0b65364bc5e23b5` both); all 23 allocated cohort squash subjects
  contain their brief row id (23/23, `git log` this session); the git window
  2026-12-12T06:09:55Z-06:15:43Z holds 25 commits on HEAD ancestry. Board LANDED
  times and the 2026-12-12T06:23:03Z probe are brief-relayed (label B) — no board
  file exists in this clone. Row-id embedded times are decoded-from-id (label D:
  the id mint pattern `t_` + YYMMDDHHMMSS + hex suffix is hub-side, not in this
  clone, so D clocks are an inference cross-checked against G/B clocks, never
  the sole support for a finding). All deltas are stdlib `datetime` subtractions
  run this session.
- PLAN: (1) state the evidence boundary with clock labels G/B/D; (2) git12 chain
  evidence table; (3) 23-row allocated cohort table from git committer times vs
  brief board times (two-clock audit); (4) findings on latency bounds, first-try
  status, brief-404/mirror evidence, squash equivalence, wave shape, and the
  refill recursion; (5) ranked options for the fleet lesson, winner first;
  (6) checker sub-agent re-runs the brief CHECK, freshness and full suite;
  (7) hold each DONE-10/10 line against the file. No code is written on this row.
- DONE-10/10: file exists non-empty; brief CHECK count >= 5; >=5 dated sources
  inside thresholds (`python3 tools/study_freshness_check.py --today 2026-12-12`
  exit 0); git12 chain addressed end to end with the READY-object absence named;
  cohort two-clock lag measured over all 23 allocated rows; ranked recipe with a
  named winner first and a measurable check; branch diff vs base lists only this
  file (harness `opencode.json` edit excluded, see Scope note); full suite green
  with its last line on the row note.

## Question

The predecessor study (wave35) audited how git12's wave32 study landed in the
2026-12-12T05:44:00Z wave and re-ranked triggering refill filing on the squash
commit first (`studies/git12-wave35-landing-1212.md:269-280`). That wave35 study
then itself landed: row t_261212054909f49213, squash eea772fd2bc4 (G clock
2026-12-12T06:13:24Z), board LANDED 2026-12-12T06:19:27Z (brief allocation for
this seat), inside the allocated wave the burst_lander flushed between board
times 2026-12-12T06:18:08Z (git2, first flip counted) and 2026-12-12T06:20:17Z
(git40, last allocated flip) (brief allocation). At the leader probe freeze
**2026-12-12T06:23:03Z**, the twenty-three allocated seats read OPEN=0 each
(brief intent; this fill23b row is the refill).

The question, in one line: **by what chain did git12's wave35 study land in the
wave37 batch, what is its READY->LANDED latency on each clock, was it first-try
with no brief-404/mirror lag on the available evidence, and what does its
landing inside the wave that re-zeroed its own seat a sixth time rank first
for the fleet?**

Out of scope: the grounds of the 7 still-blocked HELP rows (git13/git28 separate
blocked rows noted in the Scope note), the ~26 claimed rows remaining post-wave
at the brief freeze (cited as context only), the other 22 seats' individual
chains (sibling fill23b studies own them), and the git15 row named in the brief
(evidence only, not touched).

## Evidence boundary (read before the tables)

- **In-tree verifiable (label G):** squash commit eea772fd2bc4 exists in this clone
  (`git show --stat`: 1 file, 376 insertions); its committer time
  2026-12-12T06:13:24Z (stored 2026-12-12T01:13:24-05:00); the file blob at
  eea772fd2bc4 is md5-identical to HEAD (`96164cbfbe389126d0b65364bc5e23b5` both);
  all 23 allocated cohort squash subjects name their row id; the subject file's
  own READY line (`studies/git12-wave35-landing-1212.md:370`).
- **Brief-relayed (label B):** every board LANDED-note time including git12's
  06:19:27Z; the allocated wave span 06:18:08Z-06:20:17Z (129 s derived); the
  probe freeze 2026-12-12T06:23:03Z with OPEN=0 for the 23 allocated seats; the
  ~26 claimed rows remaining post-wave. No board file exists in this clone, so no B
  clock is in-tree verifiable here.
- **Decoded from row id (label D):** t_261212054909f49213 reads 2026-12-12T05:49:09Z
  and this row t_261212062322ea712a reads 2026-12-12T06:23:22Z under the visible
  YYMMDDHHMMSS pattern. The minting code is hub-side (not in this clone), so D
  clocks are labelled inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** the READY commit object
  7df0bfd3e8fe53280e5a72161e36b6ec3eb57a33 named at
  `studies/git12-wave35-landing-1212.md:370` is not present in this clone
  (`git cat-file -t` on it: fatal, could not get object info), so the exact
  READY time and any branch-internal FIX round cannot be read here. SEEN/BURST/
  mirror notes for the landed row are likewise not in this clone, so
  brief-404/mirror lag for that row is assessed on the in-clone chain only (F3).

## Evidence table — git12 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E0 | Prior probe freeze: 23 seats OPEN=0, git12 included; fill23 row filed to restore capacity | 2026-12-12T05:48:55Z | 0 (freeze) | B: `studies/git12-wave35-landing-1212.md:145` |
| E1 | Landed row t_261212054909f49213 filed (id-stamped) | 2026-12-12T05:49:09Z | 14 s after E0 | D: row id; delta vs B freeze |
| E2 | READY note inside the landed file: `READY burst/t_261212054909f49213 7df0bfd3e8fe…` | READY commit time unreadable in-clone (object absent) | READY lies in (E1, E3) — bounded, not exact | G-neg: `studies/git12-wave35-landing-1212.md:370`; `git cat-file` fatal |
| E3 | Squash commit eea772fd2bc4 on main (HEAD ancestry): `SL-GOAL study git12-wave35-landing-1212 [fill23] (burst agent git12, row t_261212054909f49213)`, 1 file, 376 insertions | 2026-12-12T06:13:24Z | 1455 s after E1 | G: `git show`/`git log` eea772fd2bc4 this session |
| E4 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T06:19:27Z | 363 s after E3; 1818 s after E1 | B: this row's brief, git12 allocation |
| E5 | Leader probe freeze: 23 allocated seats OPEN=0, git12 among them | 2026-12-12T06:23:03Z | 216 s after E4; 579 s after E3 | B: this row's brief intent |
| E6 | This fill23b row t_261212062322ea712a filed (id-stamped) | 2026-12-12T06:23:22Z | 235 s after E4; 19 s after E5; 598 s after E3 | D: this row id; deltas vs B/G clocks |

Chain reading: E2 -> E3 is the READY->squash leg (exact READY instant unreadable
in-clone, E2); E3 -> E4 is the lander-commit-to-board-flip leg, 363 s for this
row; E4 -> E5 is the flip-to-probe leg, 216 s; E5 -> E6 is the probe-to-refill
leg, 19 s. No SEEN/BURST/mirror note for t_261212054909f49213 exists in this
clone, so the chain above is the complete in-clone chain; the missing middle
notes are named in the boundary, not reconstructed.

## Cohort table — the 23 allocated rows on two clocks (git G vs board B)

Git times are squash-committer times converted to UTC (`git log --format=%cI`
this session, window 2026-12-12T06:09:55Z-06:15:43Z); board times are the brief's
LANDED-note (done_at) times (B), sorted by board time ascending. Lag = board
minus git, derived per row. The same git window holds 25 commits in total (G);
the other 2 (git3 and git6 SL-PLAN round 32 squashes at 06:11:33Z and 06:15:23Z)
are outside this brief's 23-seat allocation and are counted in F5 but given no
B clock here.

| # | Seat | Row id | Squash (G, UTC) | Board LANDED (B) | Lag s (derived) |
|---|---|---|---|---|---|
| 1 | git2 | t_261212055254c35898 | 2026-12-12T06:09:55Z | 2026-12-12T06:18:08Z | 493 |
| 2 | git4 | t_2612120552571fee47 | 2026-12-12T06:10:16Z | 2026-12-12T06:18:14Z | 478 |
| 3 | git1 | t_261212055252cc1174 | 2026-12-12T06:10:40Z | 2026-12-12T06:18:21Z | 461 |
| 4 | git5 | t_2612120552587b3b06 | 2026-12-12T06:11:06Z | 2026-12-12T06:18:25Z | 439 |
| 5 | git7 | t_26121205525817a642 | 2026-12-12T06:12:04Z | 2026-12-12T06:18:42Z | 398 |
| 6 | git33 | t_2612120521088ab0cf | 2026-12-12T06:12:15Z | 2026-12-12T06:18:50Z | 395 |
| 7 | git20 | t_261212054918219503 | 2026-12-12T06:12:21Z | 2026-12-12T06:18:55Z | 394 |
| 8 | git32 | t_261212054939b740ef | 2026-12-12T06:12:26Z | 2026-12-12T06:18:58Z | 392 |
| 9 | git26 | t_261212054928b6bca4 | 2026-12-12T06:12:39Z | 2026-12-12T06:19:02Z | 383 |
| 10 | git28 | t_26121205493256da33 | 2026-12-12T06:12:45Z | 2026-12-12T06:19:08Z | 383 |
| 11 | git13 | t_2612120549104a1927 | 2026-12-12T06:12:55Z | 2026-12-12T06:19:13Z | 378 |
| 12 | git22 | t_261212054922e71b3d | 2026-12-12T06:13:11Z | 2026-12-12T06:19:19Z | 368 |
| 13 | git12 | t_261212054909f49213 | 2026-12-12T06:13:24Z | 2026-12-12T06:19:27Z | 363 |
| 14 | git14 | t_261212052105b54ca9 | 2026-12-12T06:13:31Z | 2026-12-12T06:19:31Z | 360 |
| 15 | git36 | t_2612120521109b09ae | 2026-12-12T06:13:38Z | 2026-12-12T06:19:36Z | 358 |
| 16 | git16 | t_26121205210787591d | 2026-12-12T06:13:45Z | 2026-12-12T06:19:42Z | 357 |
| 17 | git19 | t_26121205491705f2f7 | 2026-12-12T06:13:53Z | 2026-12-12T06:19:46Z | 353 |
| 18 | git37 | t_2612120521120fcf3e | 2026-12-12T06:14:03Z | 2026-12-12T06:19:51Z | 348 |
| 19 | git17 | t_261212054914d6cd21 | 2026-12-12T06:14:25Z | 2026-12-12T06:19:54Z | 329 |
| 20 | git34 | t_261212054940772b9b | 2026-12-12T06:15:02Z | 2026-12-12T06:19:58Z | 296 |
| 21 | git23 | t_26121205492324d83e | 2026-12-12T06:15:12Z | 2026-12-12T06:20:06Z | 294 |
| 22 | git39 | t_261212054944d8d2ac | 2026-12-12T06:15:35Z | 2026-12-12T06:20:15Z | 280 |
| 23 | git40 | t_261212054945386477 | 2026-12-12T06:15:43Z | 2026-12-12T06:20:17Z | 274 |

Git span over the 23 allocated rows: 348 s (06:09:55Z-06:15:43Z); board span:
129 s (06:18:08Z-06:20:17Z). Lag range 274-493 s, spread 219 s; git12's 363 s sits
mid-band (13th of 23 on both clocks — order is preserved exactly, git committer
times strictly increasing in board order). The lag falls non-increasingly across
the wave, 493 s at the first flip to 274 s at the last (one tie at 383 s, git26/
git28), i.e. board flips compress a wider git span into a narrower board span
while holding squash order — the same falling slope as wave35, now over a much
wider band (`studies/git12-wave35-landing-1212.md:195-201`).

## Findings

- **F1 — READY->LANDED latency is bounded, not exact, for this row (sixth
  consecutive git12 wave).** The READY commit object 7df0bfd3e8fe is absent
  in-clone (E2), so the READY instant cannot be read here. What the clocks do
  support: READY->squash lies in (0, 1455 s] and READY->board-flip in
  (0, 1818 s], with filed->squash = 1455 s and filed->board = 1818 s
  (E1/E3/E4). The exact point latency the brief asks for is therefore reported
  as a bound with the absent object named — the same honest form as the five
  predecessors.
- **F2 — the squash->board leg widened sharply again, spread nearly quadrupling.**
  Over the 23 allocated rows the board flip trails the squash commit by
  274-493 s (spread 219 s, derived per row in the cohort table), vs the wave35
  band of 188-245 s (spread 57 s), the wave32 band of 149-161 s (spread 12 s),
  and the wave28 band of 201-234 s. git12's leg is 363 s, mid-band. The band
  midpoint rose 216.5 s -> 383.5 s (+167 s) wave over wave; the spread went
  12 s -> 57 s -> 219 s across the last three waves. The git span (348 s) is again
  *wider* than the board span (129 s), and the lag falls monotonically
  (non-increasing, one tie) with wave position: squash commits fan out over
  348 s, then board flips drain them in 129 s, catching up as the wave drains.
- **F3 — first-try on the available evidence; no brief-404/mirror lag in-clone.**
  The landed file carries a single READY line naming this row
  (`studies/git12-wave35-landing-1212.md:370`) and no FIX line naming this row
  anywhere in-clone (`git log --all --grep=t_261212054909f49213` returns exactly
  one commit, the squash eea772fd2bc4). Under the first-try definition (a READY
  lands with no later FIX, `studies/git48-lander-first-try-rate-1210.md`), this
  landing counts first-try on in-clone + brief evidence. The subject row's own
  scope note records its brief was readable, so no mirror-lag wait applied to
  it (`studies/git12-wave35-landing-1212.md:20-24`); the fill16b brief-404 cohort
  in this brief is a separate seat set, not this row. Caveat named, not hidden:
  a branch-internal FIX round before that READY, or a mirror delay that left no
  in-clone trace, cannot be excluded here because the READY object and the board
  notes are absent (E2, boundary).
- **F4 — squash equivalence verified for git12; cohort subjects 23/23.** The squash
  subject names row t_261212054909f49213 and seat git12, the stat is 1 file /
  376 insertions, and the blob md5 at squash and HEAD is identical
  (`96164cbfbe389126d0b65364bc5e23b5`). That is the house equivalence form: the
  LANDED sha (eea772fd2bc4, on main) differs from the READY sha (7df0bfd3e8fe,
  on the branch) exactly as a squash landing requires. All 23 allocated cohort
  squash subjects contain their brief row id (23/23 measured); the full git
  window 06:09:55Z-06:15:43Z holds 25 commits, matching the brief's 25+ row wave
  (B) — the 2 non-allocated squashes (git3, git6 SL-PLAN round 32) are
  git-landed in-window and are not this brief's seats.
- **F5 — wave shape: 129 s on the board clock for the 23 allocated flips, 348 s
  git span.** Board span 129 s for the allocated flips
  (06:18:08Z-06:20:17Z, B, derived from the allocation's first/last flips); git
  span 348 s for the 23 allocated squashes (06:09:55Z-06:15:43Z, G). Batch landing
  itself is not the bottleneck this cycle either: the measured losses are the
  274-493 s commit->flip lag (F2) and the 216 s flip->probe leg (F6), both
  downstream of the squash.
- **F6 — the refill recursion repeated a sixth time; legs traded off again.**
  This is the sixth consecutive cycle in which git12's own study landed inside
  a wave that re-zeroed git12: fill19 study landed 2026-12-12T01:42:47Z -> refill
  filed 455 s later; fill21 study landed 2026-12-12T02:27:53Z -> refill filed
  418 s later; fill20/wave27 study landed 2026-12-12T03:13:52Z -> refill filed
  152 s later; fill15/wave28 study landed 2026-12-12T04:27:39Z -> refill filed
  186 s later; fill22/wave32 study landed 2026-12-12T05:44:00Z -> refill filed
  309 s later; fill23/wave35 study landed 2026-12-12T06:19:27Z -> this fill23b
  row filed 235 s later (flip->probe 216 s at E5, probe->filing 19 s at E6).
  The flip->refill leg fell 309 s -> 235 s (-74 s) because the probe leg shrank
  (295 s -> 216 s, -79 s) while the filing pass stayed at one pass (14 s -> 19 s).
  But git12's flip lag grew 227 s -> 363 s (+136 s), so total squash->refill-row-
  filed *rose*: 598 s (E3->E6), vs 536 s last wave. Of the 598 s, the flip lag is
  now the largest single leg (363 s), ahead of the 216 s probe leg. One
  downstream leg improving while the other grows back is now the established
  pattern, not a one-wave swing.

## Ranked fleet lesson (first = do first)

1. **Trigger refill filing on the squash commit (G clock), in the lander pass
   itself — do this first.** The squash is in-clone verifiable the moment it
   lands (F4) and precedes the board flip by a measured 363 s for git12
   (274-493 s cohort band, F2). Filing the refill row at squash time removes
   all 598 s of the squash->refill span (F6): the 363 s flip lag, the 216 s
   probe leg, and the 19 s filing pass. This wave is the strongest evidence yet
   that neither downstream leg is self-limiting: across the last four waves the
   flip-lag band has swung 201-234 s, then 149-161 s, then 188-245 s, now
   274-493 s (F2), and the probe leg has swung 137 s, 175 s, 295 s, now 216 s
   (F6) — whichever leg improves, the other grows back (this wave: probe -79 s
   bought, flip lag +136 s spent, net squash->refill +62 s). Only a squash-clock
   trigger removes both legs and their trade-off. Baseline to beat next wave:
   flip->refill 235 s and squash->refill 598 s for git12 (E3->E6).
2. **Fall back to triggering on the board LANDED note, never on the probe.** If
   a git-clock trigger is unavailable on the filing side, the LANDED note (B)
   still cuts the 216 s flip->probe leg (F6) and keeps the 363 s lag as a known,
   measured cost. This ranks second only because option 1 removes strictly more
   of the measured span — and because the flip lag it leaves behind is the leg
   now widening fastest (F2).
3. **Make the READY commit reachable (push the branch ref) so READY->LANDED is
   exact, not bounded.** F1's bound exists solely because the READY object
   7df0bfd3e8fe is absent in-clone, for the sixth consecutive git12 wave.
   One-push reachability converts every future wave's READY->LANDED latency
   from a (filed, squash) interval into a point measurement, and makes F3's
   first-try reading branch-verifiable instead of in-clone-only. This removes
   no latency; it removes the named ignorance — do it alongside option 1, not
   instead of it.
4. **Do not pre-file refill rows before the landing verdict.** Pre-filing could
   compress the 235 s leg toward zero, but at this brief freeze ~26 claimed rows
   still remained post-wave (B, brief) — a pre-filed refill against an
   unverdicted landing risks duplicate seats chasing a row that may yet be FIXed
   back. The measured saving (<=235 s) does not pay for duplicate-seat cleanup
   risk on this evidence, and option 1 achieves the same compression without the
   verdict risk.
5. **Probe-cadence refill (status quo) — last.** It produced 455 s, then 418 s,
   then 152 s, then 186 s, then 309 s, now 235 s flip->refill legs across six
   waves (F6): the probe leg is not converging (137 s -> 175 s -> 295 s ->
   216 s). Keep it only as the safety net under options 1-2, never as the
   trigger.

Measurable check for the next wave (same clocks, same labels): squash->refill-row
filed for git12 drops from 598 s toward one filing pass under option 1, or
flip->refill drops from 235 s toward one filing pass under option 2;
READY->LANDED reports a point value (not a bound) under option 3; no seat is
filed twice under option 4's rejection. A squash->board lag outside the
274-493 s band, or a flip->refill leg still >=216 s (the current probe leg
alone), is reported as the trigger not landing, not hidden.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-12). Tool sources
are dated within 60 days; proven math above is flagged and excluded from this count.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: this row's fill23b brief — LANDED times for the 23 seats, 25+ row wave, 06:23:03Z probe, ~26 claimed rows, HELP/fill16b/git15 context | 2026-12-12 | row t_261212062322ea712a brief (hub, quoted in E4-E5 and the cohort table) | tool | Every B-labelled clock; the question itself |
| S2 | tool: predecessor wave35 study (this seat) — READY line, prior-wave chain, 536 s baseline, ranked winner, brief-readable note | 2026-12-12 | `studies/git12-wave35-landing-1212.md:1-25,141-203,267-312,370` | tool | E0-E2; F2/F6 recursion; criteria reuse |
| S3 | tool: cohort squash commits on HEAD ancestry — committer times, subjects, stats, blob identity | 2026-12-12 | `git log`/`git show` eea772fd2bc4 + 22 sibling shas (cohort table) | tool | E3; F2 two-clock lag; F4 equivalence |
| S4 | tool: wave32 study (this seat) — prior recursion legs 455 s / 418 s / 152 s / 186 s | 2026-12-12 | `studies/git12-wave32-landing-1212.md` | tool | F6 recursion legs |
| S5 | tool: fill19/fill27 landed-rate study — two-clock git-vs-board lag method | 2026-12-12 | `studies/fill19-fill27-landed-rate-1212.md` | tool | Method for F2/cohort table |
| S6 | tool: lander wave batching study — batching rule and clock shift | 2026-12-11 | `studies/lander-wave-batching-1210.md` | tool | F2/F5 reading |
| S7 | tool: done-taxonomy study — LANDED-note semantics, squash sha normal case | 2026-12-11 | `studies/done-taxonomy-1210.md` | tool | F4 reading |
| S8 | tool: READY-to-LANDED latency study — latency bounds precedent | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | tool | F1 bound form |
| S9 | tool: lander first-try-rate study — first-try definition | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | tool | F3 definition |

Dated sources inside thresholds: S1-S9 = 9 sources (S1-S5 dated 2026-12-12; S6-S7
2026-12-11; S8-S9 2026-12-10).

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave37-landing-1212.md` (must be >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git12-wave37-landing-1212.md` (exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only `studies/git12-wave37-landing-1212.md` added by this row (pre-existing harness `opencode.json` edit excluded, see Scope note)

## Row note (for row t_261212062322ea712a)

- Stand-down (done-when 0): checked 2026-12-12 on base 406e282 — target
  file absent in `studies/`; no `wave37` slug in tree; no sibling landing
  stands this row down.
- Chain: id-filed 2026-12-12T05:49:09Z (D) -> READY 7df0bfd3e8fe… (object absent
  in-clone, bounded filed<squash) -> squash eea772fd2bc4 2026-12-12T06:13:24Z (G,
  1455 s after id) -> board flip 2026-12-12T06:19:27Z (B, lag 363 s) -> probe
  OPEN=0 2026-12-12T06:23:03Z (B) -> this refill row 2026-12-12T06:23:22Z (D).
- First-try: yes on in-clone + brief evidence (single READY line, no later FIX
  naming this row, no brief-404/mirror trace in-clone; branch-internal caveat
  named, F3).
- Squash equivalence: verified for git12 (subject + 1-file stat + md5-identical
  blob eea772fd2bc4 vs HEAD); cohort subjects 23/23 name their row ids; git
  window holds 25 commits (F4).
- Winner: trigger refill filing on the squash commit in the lander pass (ranked
  lesson 1) — removes the full 598 s squash->refill span (363 s flip lag + 216 s
  probe leg + 19 s filing pass, F6); baseline to beat next wave: flip->refill
  235 s, squash->refill 598 s (F6).
- CHECK outputs (checker sub-agent run, 2026-12-12; grep re-measured after this
  note was written into the file): brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave37-landing-1212.md` -> 84,
  exit 0; freshness -> `dated=13 oldest=2026-12-10 reference=2026-12-12`, exit 0,
  no STALE; `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed, exit 0
  (last line: `5069 passed, 4 skipped, 309 xfailed in 94.21s (0:01:34)`);
  adversarial spot-checks (eea772fd2bc4 subject/time/stat, md5 equivalence,
  single grep hit, absent READY object, cohort lags 274-493 s over 23/23 rows)
  all match this file.

READY burst/t_261212062322ea712a 87504faf613fac748b3e65c730472ceb3a9f68d7
(The sha above is this study's first commit on the branch; this READY line lands
in the follow-up commit, the predecessor precedent.)

## FILES

studies/git12-wave37-landing-1212.md (new, this file only)
