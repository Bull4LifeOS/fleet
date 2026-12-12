# git12 wave35 landing: the wave32 study landed at 05:44:00Z — fifth refill recursion, flip lag widened to 188-245 s, probe leg grew to 295 s

Row audited (just-landed): t_261212043045716596 (SL-GOAL study, git12, fill22 / cycle138 replacements), board done 2026-12-12T05:44:00Z. Slug: `git12-wave32-landing-1212`.
This audit row: t_261212054909f49213 (SL-GOAL study, git12, fill23 / cycle146 replacements). Slug: `git12-wave35-landing-1212`.
Study date: 2026-12-12. Seat: git12.

Date: 2026-12-12
Evidence freeze: 2026-12-12T05:55:30Z (git measured this session on HEAD 7b37e40f2c6d, branch burst/t_261212054909f49213; brief freezes labelled B).
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before the
study date); method sources after 2024-12-12 (2 years); proven math flagged any age
and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: studies/git12-wave35-landing-1212.md (new; nothing else changed by this row)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree,
present before this row's first edit and not row work (precedent
`studies/git12-wave32-landing-1212.md:16-19`); it is neither committed nor
reverted here. Only this study file is added by this row. The ~10 READY rows still
awaiting verdicts at the brief freeze (brief, labelled B below), the fill16b
claimed-stuck BURST brief-404 rows (mirror lag per brief — this row's brief was
readable, so no wait applied here; the audited row's own brief was likewise
readable, `studies/git12-wave32-landing-1212.md:20-24`), the git15 todo row
re-offered with FIX closed on main 3adb381 (brief, evidence only), and the
separate HELP-blocked rows (git13/git21/git28/git29 seats per brief; no blocked
row is named for git12) are context only — not touched.

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study answering one question end to end: git12's own wave32 study
  `studies/git12-wave32-landing-1212.md` (row t_261212043045716596) LANDED at
  board time 2026-12-12T05:44:00Z inside the 25-row burst_lander wave of
  05:43:28Z-05:44:26Z — audit its full chain (row id -> READY -> squash -> board
  LANDED flip), bound READY->LANDED latency on stated clocks, say whether the
  landing was first-try and whether any brief-404/mirror lag touched it on the
  available evidence, verify the squash equivalence myself, and rank the fleet
  lesson. Done-when: evidence table with row ids + timestamps + the LANDED
  (squash) sha; >=5 dated sources inside thresholds; a ranked conclusion with
  the first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave35-landing-1212.md` >= 5;
  freshness check exit 0; `git status` shows only this file added by this row.
  Stand-down (done-when 0): target file absent on this base, no `wave35` study in
  `studies/` (checked 2026-12-12 before any edit), so no sibling landing stands
  this row down.
- BEST: reuse-after-audit, then measure only the new wave. Read first (all in-tree):
  `studies/git12-wave32-landing-1212.md` (2026-12-12, this seat's wave32 study —
  owns the subject row's READY line, its brief-readable note, the two-clock lag
  method, and the 347 s squash->refill baseline);
  `studies/git12-wave28-landing-1212.md` (2026-12-12, owns the earlier recursion
  legs); `studies/git1-wave33-landing-1212.md` (2026-12-12, latest wave-numbered
  audit form);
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
  predecessor precedent and no door pass is claimed.
- DATA: measured on this base (HEAD 7b37e40f2c6d, branch
  burst/t_261212054909f49213) at freeze 2026-12-12T05:55:30Z before any edit:
  target file absent; subject squash commit 164373f1a9aa present in-clone
  (committer 2026-12-12T00:40:13-05:00 = 05:40:13Z; subject names row
  t_261212043045716596, 1 file, 378 insertions, parent 572c534e0e3d; md5 of
  `studies/git12-wave32-landing-1212.md` identical at the squash and at HEAD:
  26d2e225e27c3b8ba08ef0e3959a5b11 both); all 23 allocated cohort squash subjects
  contain their brief row id (23/23, `git log` this session); the git window
  2026-12-12T05:35:00Z-05:45:00Z holds 25 commits on HEAD ancestry. Board LANDED
  times and the 2026-12-12T05:48:55Z probe are brief-relayed (label B) — no board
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

The predecessor study (wave32) audited how git12's wave28 study landed in the
2026-12-12T04:27:39Z wave and re-ranked triggering refill filing on the squash
commit first (`studies/git12-wave32-landing-1212.md:270-282`). That wave32 study
then itself landed: row t_261212043045716596, squash 164373f1a9aa (G clock
2026-12-12T05:40:13Z), board LANDED 2026-12-12T05:44:00Z (brief allocation for
this seat), inside the 25-row wave the burst_lander flushed between board times
2026-12-12T05:43:28Z (git34, first flip) and 2026-12-12T05:44:26Z (git28, last
flip) (brief allocation). At the leader probe freeze **2026-12-12T05:48:55Z**,
the twenty-three allocated seats read OPEN=0 each (brief intent; this fill23 row
is the refill).

The question, in one line: **by what chain did git12's wave32 study land in the
wave35 batch, what is its READY->LANDED latency on each clock, was it first-try
with no brief-404/mirror lag on the available evidence, and what does its
landing inside the wave that re-zeroed its own seat a fifth time rank first
for the fleet?**

Out of scope: the grounds of the still-blocked HELP rows, the ~10 READY rows
awaiting verdicts at the brief freeze (cited as context only), the other 22
seats' individual chains (sibling fill23 studies own them), and the git15 row
named in the brief (evidence only, not touched).

## Evidence boundary (read before the tables)

- **In-tree verifiable (label G):** squash commit 164373f1a9aa exists in this clone
  (`git show --stat`: 1 file, 378 insertions); its committer time
  2026-12-12T05:40:13Z (stored 2026-12-12T00:40:13-05:00); the file blob at
  164373f1a9aa is md5-identical to HEAD (`26d2e225e27c3b8ba08ef0e3959a5b11` both);
  all 23 allocated cohort squash subjects name their row id; the subject file's
  own READY line (`studies/git12-wave32-landing-1212.md:372`).
- **Brief-relayed (label B):** every board LANDED-note time including git12's
  05:44:00Z; the 25-row wave span 05:43:28Z-05:44:26Z (58 s derived); the probe
  freeze 2026-12-12T05:48:55Z with OPEN=0 for the 23 allocated seats; the ~10
  READY rows awaiting verdicts. No board file exists in this clone, so no B
  clock is in-tree verifiable here.
- **Decoded from row id (label D):** t_261212043045716596 reads 2026-12-12T04:30:45Z
  and this row t_261212054909f49213 reads 2026-12-12T05:49:09Z under the visible
  YYMMDDHHMMSS pattern. The minting code is hub-side (not in this clone), so D
  clocks are labelled inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** the READY commit object
  f8fcc50041f1fd79678fab27345a825621282f65 named at
  `studies/git12-wave32-landing-1212.md:372` is not present in this clone
  (`git cat-file -t` on it: fatal, could not get object info), so the exact
  READY time and any branch-internal FIX round cannot be read here. SEEN/BURST/
  mirror notes for the landed row are likewise not in this clone, so
  brief-404/mirror lag for that row is assessed on the in-clone chain only (F3).

## Evidence table — git12 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E0 | Prior probe freeze: 22 seats OPEN=0, git12 included; fill22 row filed to restore capacity | 2026-12-12T04:30:34Z | 0 (freeze) | B: `studies/git12-wave32-landing-1212.md:153` |
| E1 | Landed row t_261212043045716596 filed (id-stamped) | 2026-12-12T04:30:45Z | 11 s after E0 | D: row id; delta vs B freeze |
| E2 | READY note inside the landed file: `READY burst/t_261212043045716596 f8fcc50041f1…` | READY commit time unreadable in-clone (object absent) | READY lies in (E1, E3) — bounded, not exact | G-neg: `studies/git12-wave32-landing-1212.md:372`; `git cat-file` fatal |
| E3 | Squash commit 164373f1a9aa on main (HEAD ancestry): `SL-GOAL study git12-wave32-landing-1212 [fill22] (burst agent git12, row t_261212043045716596)`, 1 file, 378 insertions | 2026-12-12T05:40:13Z | 4168 s (69.5 min) after E1 | G: `git show`/`git log` 164373f1a9aa this session |
| E4 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T05:44:00Z | 227 s after E3; 4395 s (73.3 min) after E1 | B: this row's brief, git12 allocation |
| E5 | Leader probe freeze: 23 allocated seats OPEN=0, git12 among them | 2026-12-12T05:48:55Z | 295 s after E4; 522 s after E3 | B: this row's brief intent |
| E6 | This fill23 row t_261212054909f49213 filed (id-stamped) | 2026-12-12T05:49:09Z | 309 s after E4; 14 s after E5; 536 s after E3 | D: this row id; deltas vs B/G clocks |

Chain reading: E2 -> E3 is the READY->squash leg (exact READY instant unreadable
in-clone, E2); E3 -> E4 is the lander-commit-to-board-flip leg, 227 s for this
row; E4 -> E5 is the flip-to-probe leg, 295 s; E5 -> E6 is the probe-to-refill
leg, 14 s. No SEEN/BURST/mirror note for t_261212043045716596 exists in this
clone, so the chain above is the complete in-clone chain; the missing middle
notes are named in the boundary, not reconstructed.

## Cohort table — the 23 allocated rows on two clocks (git G vs board B)

Git times are squash-committer times converted to UTC (`git log --format=%cI`
this session, window 2026-12-12T05:35:00Z-05:45:00Z); board times are the brief's
LANDED-note (done_at) times (B), sorted by board time ascending. Lag = board
minus git, derived per row. The same git window holds 25 commits in total (G);
the other 2 (git9 SL-PLAN round 31, git4 wave33 study) are outside this brief's
23-seat allocation and are counted in F5 but given no B clock here.

| # | Seat | Row id | Squash (G, UTC) | Board LANDED (B) | Lag s (derived) |
|---|---|---|---|---|---|
| 1 | git34 | t_2612120418497750a6 | 2026-12-12T05:39:23Z | 2026-12-12T05:43:28Z | 245 |
| 2 | git18 | t_261212041839354b2a | 2026-12-12T05:39:27Z | 2026-12-12T05:43:32Z | 245 |
| 3 | git32 | t_261212043102c6fab2 | 2026-12-12T05:39:36Z | 2026-12-12T05:43:34Z | 238 |
| 4 | git13 | t_261212043047170d4e | 2026-12-12T05:39:39Z | 2026-12-12T05:43:36Z | 237 |
| 5 | git20 | t_261212041842da1097 | 2026-12-12T05:39:42Z | 2026-12-12T05:43:39Z | 237 |
| 6 | git35 | t_261212043104c9fd64 | 2026-12-12T05:39:49Z | 2026-12-12T05:43:43Z | 234 |
| 7 | git39 | t_261212043107b24334 | 2026-12-12T05:39:51Z | 2026-12-12T05:43:46Z | 235 |
| 8 | git26 | t_26121204305219550d | 2026-12-12T05:39:54Z | 2026-12-12T05:43:48Z | 234 |
| 9 | git24 | t_261212041845df29ee | 2026-12-12T05:39:58Z | 2026-12-12T05:43:51Z | 233 |
| 10 | git19 | t_261212041840d98f3e | 2026-12-12T05:40:06Z | 2026-12-12T05:43:56Z | 230 |
| 11 | git31 | t_2612120431014ddc95 | 2026-12-12T05:40:09Z | 2026-12-12T05:43:58Z | 229 |
| 12 | git12 | t_261212043045716596 | 2026-12-12T05:40:13Z | 2026-12-12T05:44:00Z | 227 |
| 13 | git40 | t_261212043109b7c98f | 2026-12-12T05:40:18Z | 2026-12-12T05:44:03Z | 225 |
| 14 | git3 | t_26121204525855e141 | 2026-12-12T05:40:22Z | 2026-12-12T05:44:06Z | 224 |
| 15 | git17 | t_2612120418372ef9cd | 2026-12-12T05:40:26Z | 2026-12-12T05:44:08Z | 222 |
| 16 | git27 | t_261212043054f5c433 | 2026-12-12T05:40:34Z | 2026-12-12T05:44:10Z | 216 |
| 17 | git6 | t_261212045305afbb35 | 2026-12-12T05:40:41Z | 2026-12-12T05:44:12Z | 211 |
| 18 | git29 | t_261212043057e56542 | 2026-12-12T05:40:49Z | 2026-12-12T05:44:15Z | 206 |
| 19 | git30 | t_2612120430593333dc | 2026-12-12T05:40:54Z | 2026-12-12T05:44:17Z | 203 |
| 20 | git21 | t_2612120418442d629b | 2026-12-12T05:41:01Z | 2026-12-12T05:44:19Z | 198 |
| 21 | git22 | t_261212044811b7290d | 2026-12-12T05:41:06Z | 2026-12-12T05:44:21Z | 195 |
| 22 | git23 | t_261212043049106796 | 2026-12-12T05:41:12Z | 2026-12-12T05:44:24Z | 192 |
| 23 | git28 | t_261212043055e00a7c | 2026-12-12T05:41:18Z | 2026-12-12T05:44:26Z | 188 |

Git span over the 23 allocated rows: 115 s (05:39:23Z-05:41:18Z); board span:
58 s (05:43:28Z-05:44:26Z). Lag range 188-245 s, spread 57 s; git12's 227 s sits
mid-band (12th of 23 on both clocks — order is preserved exactly). The lag falls
across the wave, 245 s at the first flips to 188 s at the last (one +1 s step at
git39), i.e. board flips compress a wider git span into a narrower board span
while holding squash order — the reverse slope of wave32, where the lag rose
149-161 s across the wave (`studies/git12-wave32-landing-1212.md:197-203`).

## Findings

- **F1 — READY->LANDED latency is bounded, not exact, for this row (fifth
  consecutive git12 wave).** The READY commit object f8fcc50041f1 is absent
  in-clone (E2), so the READY instant cannot be read here. What the clocks do
  support: READY->squash lies in (0, 4168 s] and READY->board-flip in
  (0, 4395 s], with filed->squash = 4168 s and filed->board = 4395 s
  (E1/E3/E4). The exact point latency the brief asks for is therefore reported
  as a bound with the absent object named — the same honest form as the four
  predecessors.
- **F2 — the squash->board leg widened and reversed slope.** Over the 23
  allocated rows the board flip trails the squash commit by 188-245 s (spread
  57 s, derived per row in the cohort table), vs the wave32 band of 149-161 s
  (spread 12 s) and the wave28 band of 201-234 s. git12's leg is 227 s, mid-band.
  The band centre rose ~72 s wave over wave (155 s -> 216 s midpoint); the spread
  quintupled (12 s -> 57 s). The git span (115 s) is now *wider* than the board
  span (58 s) — again the reverse of wave32 (42 s git / 54 s board) — and the lag
  now falls with wave position instead of rising: squash commits fan out over
  115 s, then board flips drain them in 58 s, catching up as the wave drains.
- **F3 — first-try on the available evidence; no brief-404/mirror lag in-clone.**
  The landed file carries a single READY line naming this row
  (`studies/git12-wave32-landing-1212.md:372`) and no FIX line naming this row
  anywhere in-clone (`git log --all --grep=t_261212043045716596` returns exactly
  one commit, the squash 164373f1a9aa). Under the first-try definition (a READY
  lands with no later FIX, `studies/git48-lander-first-try-rate-1210.md`), this
  landing counts first-try on in-clone + brief evidence. The subject row's own
  scope note records its brief was readable, so no mirror-lag wait applied to
  it (`studies/git12-wave32-landing-1212.md:20-24`); the fill16b brief-404 cohort
  in this brief is a separate seat set, not this row. Caveat named, not hidden:
  a branch-internal FIX round before that READY, or a mirror delay that left no
  in-clone trace, cannot be excluded here because the READY object and the board
  notes are absent (E2, boundary).
- **F4 — squash equivalence verified for git12; cohort subjects 23/23.** The squash
  subject names row t_261212043045716596 and seat git12, the stat is 1 file /
  378 insertions, and the blob md5 at squash and HEAD is identical
  (`26d2e225e27c3b8ba08ef0e3959a5b11`). That is the house equivalence form: the
  LANDED sha (164373f1a9aa, on main) differs from the READY sha (f8fcc50041f1,
  on the branch) exactly as a squash landing requires. All 23 allocated cohort
  squash subjects contain their brief row id (23/23 measured); the full git
  window holds 25 commits, matching the brief's 25-row wave (B) — the 2
  non-allocated squashes (git9, git4) are git-landed in-window and are not this
  brief's seats.
- **F5 — wave shape: 25 in 58 s on the board clock, 23 in a 115 s git span.**
  Board span 58 s for the brief's 25-row wave (05:43:28Z-05:44:26Z, B, derived
  from the allocation's first/last flips); git span 115 s for the 23 allocated
  squashes (05:39:23Z-05:41:18Z, G). Batch landing itself is not the bottleneck
  this cycle either: the measured losses are the 188-245 s commit->flip lag (F2)
  and the 295 s flip->probe leg (F6), both downstream of the squash.
- **F6 — the refill recursion repeated a fifth time; the probe leg grew again.**
  This is the fifth consecutive cycle in which git12's own study landed inside
  a wave that re-zeroed git12: fill19 study landed 2026-12-12T01:42:47Z -> refill
  filed 455 s later; fill21 study landed 2026-12-12T02:27:53Z -> refill filed
  418 s later; fill20/wave27 study landed 2026-12-12T03:13:52Z -> refill filed
  152 s later; fill15/wave28 study landed 2026-12-12T04:27:39Z -> refill filed
  186 s later; fill22/wave32 study landed 2026-12-12T05:44:00Z -> this fill23
  row filed 309 s later (flip->probe 295 s at E5, probe->filing 14 s at E6).
  The flip->refill leg rose 186 s -> 309 s (+123 s) driven by the probe leg
  (175 s -> 295 s, +120 s) while the probe->filing leg stayed at one pass
  (11 s -> 14 s). Total squash->refill-row-filed for git12 this wave: 536 s
  (E3->E6), vs 347 s last wave — the wider flip lag (F2, 161 s -> 227 s for
  git12) and the longer probe leg compounded instead of trading off. Of the
  536 s, the probe leg is now the largest single leg (295 s), ahead of the
  227 s flip lag.

## Ranked fleet lesson (first = do first)

1. **Trigger refill filing on the squash commit (G clock), in the lander pass
   itself — do this first.** The squash is in-clone verifiable the moment it
   lands (F4) and precedes the board flip by a measured 227 s for git12
   (188-245 s cohort band, F2). Filing the refill row at squash time removes
   all 536 s of the squash->refill span (F6): the 227 s flip lag, the 295 s
   probe leg, and the 14 s filing pass. This wave proves neither downstream
   leg is self-limiting: across five waves the flip lag has swung 201-234 s,
   then 149-161 s, now 188-245 s (F2), and the probe leg has swung 137 s,
   175 s, now 295 s (F6) — whichever leg improves, the other grows back, so
   waiting on either downstream signal leaves a ~190-295 s leg in place. Only
   a squash-clock trigger removes both. Baseline to beat next wave: flip->refill
   309 s and squash->refill 536 s for git12 (E3->E6).
2. **Fall back to triggering on the board LANDED note, never on the probe.** If
   a git-clock trigger is unavailable on the filing side, the LANDED note (B)
   still cuts the 295 s flip->probe leg (F6) — now the larger single leg —
   and keeps the 227 s lag as a known, measured cost. This ranks second only
   because option 1 removes strictly more of the measured span.
3. **Make the READY commit reachable (push the branch ref) so READY->LANDED is
   exact, not bounded.** F1's bound exists solely because the READY object
   f8fcc50041f1 is absent in-clone, for the fifth consecutive git12 wave.
   One-push reachability converts every future wave's READY->LANDED latency
   from a (filed, squash) interval into a point measurement, and makes F3's
   first-try reading branch-verifiable instead of in-clone-only. This removes
   no latency; it removes the named ignorance — do it alongside option 1, not
   instead of it.
4. **Do not pre-file refill rows before the landing verdict.** Pre-filing could
   compress the 309 s leg toward zero, but at this freeze ~10 READY rows still
   awaited verdicts (B, brief) — a pre-filed refill against an unverdicted
   landing risks duplicate seats chasing a row that may yet be FIXed back.
   The measured saving (<=309 s) does not pay for duplicate-seat cleanup risk
   on this evidence, and option 1 achieves the same compression without the
   verdict risk.
5. **Probe-cadence refill (status quo) — last.** It produced 455 s, then 418 s,
   then 152 s, then 186 s, now 309 s flip->refill legs across five waves (F6):
   the probe leg is not converging (137 s -> 175 s -> 295 s). Keep it only as
   the safety net under options 1-2, never as the trigger.

Measurable check for the next wave (same clocks, same labels): squash->refill-row
filed for git12 drops from 536 s toward one filing pass under option 1, or
flip->refill drops from 309 s toward one filing pass under option 2;
READY->LANDED reports a point value (not a bound) under option 3; no seat is
filed twice under option 4's rejection. A squash->board lag outside the
188-245 s band, or a flip->refill leg still >=295 s (the current probe leg
alone), is reported as the trigger not landing, not hidden.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-12). Tool sources
are dated within 60 days; proven math above is flagged and excluded from this count.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: this row's fill23 brief — LANDED times for the 23 seats, 25-row wave, 05:48:55Z probe, verdict-pending READYs, fill16b mirror-lag context | 2026-12-12 | row t_261212054909f49213 brief (hub, quoted in E4-E5 and the cohort table) | tool | Every B-labelled clock; the question itself |
| S2 | tool: predecessor wave32 study (this seat) — READY line, prior-wave chain, 347 s baseline, ranked winner, brief-readable note | 2026-12-12 | `studies/git12-wave32-landing-1212.md:1-24,144-203,372` | tool | E0-E2; F2/F6 recursion; criteria reuse |
| S3 | tool: cohort squash commits on HEAD ancestry — committer times, subjects, stats, blob identity | 2026-12-12 | `git log`/`git show` 164373f1a9aa + 22 sibling shas (cohort table) | tool | E3; F2 two-clock lag; F4 equivalence |
| S4 | tool: wave28 study (this seat) — prior recursion legs 455 s / 418 s / 152 s | 2026-12-12 | `studies/git12-wave28-landing-1212.md` | tool | F6 recursion legs |
| S5 | tool: wave33 landing audit (git1) — latest wave-numbered audit form | 2026-12-12 | `studies/git1-wave33-landing-1212.md` | tool | Form precedent (Scope note, stand-down) |
| S6 | tool: fill19/fill27 landed-rate study — two-clock git-vs-board lag method | 2026-12-12 | `studies/fill19-fill27-landed-rate-1212.md` | tool | Method for F2/cohort table |
| S7 | tool: lander wave batching study — batching rule and clock shift | 2026-12-11 | `studies/lander-wave-batching-1210.md` | tool | F2/F5 reading |
| S8 | tool: done-taxonomy study — LANDED-note semantics, squash sha normal case | 2026-12-11 | `studies/done-taxonomy-1210.md` | tool | F4 reading |
| S9 | tool: lander first-try-rate study — first-try definition | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | tool | F3 definition |

Dated sources inside thresholds: S1-S9 = 9 sources (S1-S6 dated 2026-12-12; S7-S8
2026-12-11; S9 2026-12-10).

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave35-landing-1212.md` (must be >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git12-wave35-landing-1212.md` (exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only `studies/git12-wave35-landing-1212.md` added by this row (pre-existing harness `opencode.json` edit excluded, see Scope note)

## Row note (for row t_261212054909f49213)

- Stand-down (done-when 0): checked 2026-12-12 on base 7b37e40f2c6d — target
  file absent in `studies/`; no `wave35` slug in tree; no sibling landing
  stands this row down.
- Chain: id-filed 2026-12-12T04:30:45Z (D) -> READY f8fcc50041f1… (object absent
  in-clone, bounded filed<squash) -> squash 164373f1a9aa 2026-12-12T05:40:13Z (G,
  4168 s after id) -> board flip 2026-12-12T05:44:00Z (B, lag 227 s) -> probe
  OPEN=0 2026-12-12T05:48:55Z (B) -> this refill row 2026-12-12T05:49:09Z (D).
- First-try: yes on in-clone + brief evidence (single READY line, no later FIX
  naming this row, no brief-404/mirror trace in-clone; branch-internal caveat
  named, F3).
- Squash equivalence: verified for git12 (subject + 1-file stat + md5-identical
  blob 164373f1a9aa vs HEAD); cohort subjects 23/23 name their row ids; git
  window holds 25 commits (F4).
- Winner: trigger refill filing on the squash commit in the lander pass (ranked
  lesson 1) — removes the full 536 s squash->refill span (227 s flip lag + 295 s
  probe leg + 14 s filing pass, F6); baseline to beat next wave: flip->refill
  309 s, squash->refill 536 s (F6).
- CHECK outputs (checker sub-agent run, 2026-12-12; grep re-measured after this
  note was written into the file): brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave35-landing-1212.md` -> 83,
  exit 0; freshness -> `dated=13 oldest=2026-12-10 reference=2026-12-12`, exit 0,
  no STALE; `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed, exit 0
  (last line: `5069 passed, 4 skipped, 309 xfailed in 110.09s (0:01:50)`);
  adversarial spot-checks (164373f1a9aa subject/time/stat, md5 equivalence,
  single grep hit, absent READY object, cohort lags 188-245 s over 23/23 rows)
  all match this file.

READY burst/t_261212054909f49213 7df0bfd3e8fe53280e5a72161e36b6ec3eb57a33
(The sha above is this study's first commit on the branch; this READY line lands
in the follow-up commit, the predecessor precedent.)

## FILES

studies/git12-wave35-landing-1212.md (new, this file only)
