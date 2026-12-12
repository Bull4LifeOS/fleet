# git12 wave27 landing: the fill21 zero-recovery study landed last-but-five in the 02:27Z wave — meta-audit, second turn

Row: t_261212023451022c87 (SL-GOAL study, git12, fill20 / cycle125 replacements). Slug: `git12-wave27-landing-1212`.
Study date: 2026-12-12. Seat: git12.
Just-landed row audited: t_2612120150223e79cc (`studies/git12-zero-recovery-landing-1212.md`), board done 2026-12-12T02:27:53Z.

Date: 2026-12-12
Evidence freeze: 2026-12-12T02:57:12Z (git measured this session on HEAD a6c08562fa2b; brief freezes below).
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before the
study date); method sources after 2024-12-12 (2 years); proven math flagged any age
and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: studies/git12-wave27-landing-1212.md (new; nothing else changed by this row)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree,
present before this row's first edit and not row work (precedent
`studies/git12-zero-recovery-landing-1212.md:13-16`); it is neither committed nor
reverted here. After this row's commits the branch diff vs base lists exactly one
path, this file. The 5 READY rows awaiting verdicts at the brief freeze
(git1/git3/git4/git5/git6, READYs 2026-12-12T02:11Z-02:14Z, labelled B below) and the
separate blocked rows are context only — not touched by this row.

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study answering one question end to end: git12's own fill21 study
  `studies/git12-zero-recovery-landing-1212.md` (row t_2612120150223e79cc) LANDED at
  board time 2026-12-12T02:27:53Z inside the 25-row burst_lander wave of
  02:27:41Z-02:28:38Z — audit its full chain (row id -> READY -> squash -> board
  LANDED flip), bound READY->LANDED latency on stated clocks, say whether the
  landing was first-try on the available evidence, verify the squash equivalence
  myself, and rank the fleet lesson. Done-when: evidence table with row ids +
  timestamps + the LANDED (squash) sha; >=5 dated sources inside thresholds; a
  ranked conclusion with the first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave27-landing-1212.md` >= 5;
  freshness check exit 0; `git status` shows only this file added by this row.
  Stand-down (done-when 0): target file absent on this base and no
  `studies/*wave27*` file exists in this clone (checked 2026-12-12 before any
  edit), so no sibling landing stands this row down.
- BEST: reuse-after-audit, then measure only the gap. Read first (all in-tree):
  `studies/git12-zero-recovery-landing-1212.md` (2026-12-12, this seat's fill21
  study — owns the subject row's READY line and the previous wave's two-clock
  method);
  `studies/fill19-fill27-landed-rate-1212.md` (2026-12-12, owns the two-clock
  git-vs-board lag method);
  `studies/wave-landing-0126-audit-1212.md` (2026-12-12, owns a prior wave audit);
  `studies/lander-wave-batching-1210.md` (2026-12-11, owns wave batching and the
  git-vs-board clock shift);
  `studies/done-taxonomy-1210.md` (2026-12-11, owns LANDED-note semantics: the
  LANDED sha is the sha on main after landing, `LANDED.sha != READY.sha` normal);
  `studies/ready-to-landed-latency-1210.md` (2026-12-10, owns READY->LANDED bounds);
  `studies/git48-lander-first-try-rate-1210.md` (2026-12-10, owns the first-try
  definition: a READY lands with no later FIX).
  `ls tools/` on this base shows only `study_freshness_check.py` (no
  `tools/test_study_door.py` in this checkout), so this 5-part note rides in this
  file per the predecessor precedent and no door pass is claimed.
- DATA: measured on this base (HEAD a6c08562fa2b, branch
  burst/t_261212023451022c87) at freeze 2026-12-12T02:57:12Z before any edit:
  target file absent; squash commit 3f45433cf0ca857c9d0fee518b932d032fcf0f30 present
  in-clone (committer 2026-12-12T02:24:23Z, subject names row
  t_2612120150223e79cc, 1 file, 403 insertions, parent 608e5b405209; md5 of
  `studies/git12-zero-recovery-landing-1212.md` identical at the squash and at HEAD:
  f9711fe444c944a61fba045f107eac90 both); all 20 allocated cohort squash subjects
  contain their brief row id (20/20, `git log` this session); the git window
  2026-12-12T02:20:00Z-02:35:00Z holds 25 commits (the 20 allocated plus git1 and
  the four SL-PLAN rows git3/git4/git5/git6). Board LANDED times, the
  2026-12-12T02:34:33Z probe, and the still-awaiting-verdict READYs are
  brief-relayed (label B) — no board file exists in this clone (`.superleader/`
  absent). Row-id embedded times are decoded-from-id (label D: the id mint pattern
  `t_` + YYMMDDHHMMSS + hex suffix is hub-side, not in this clone, so D clocks are
  an inference cross-checked against G/B clocks, never the sole support for a
  finding). All deltas are stdlib `datetime` subtractions run this session.
- PLAN: (1) state the evidence boundary with clock labels G/B/D; (2) git12 chain
  evidence table; (3) 20-row cohort table from git committer times vs brief board
  times (two-clock audit); (4) findings on latency bounds, first-try status,
  squash equivalence, wave shape, and the refill recursion; (5) ranked options
  for the fleet lesson, winner first; (6) checker sub-agent re-runs the brief
  CHECK, freshness and full suite; (7) hold each DONE-10/10 line against the file.
  No code is written on this row.
- DONE-10/10: file exists non-empty; brief CHECK count >= 5; >=5 dated sources
  inside thresholds (`python3 tools/study_freshness_check.py --today 2026-12-12`
  exit 0); git12 chain addressed end to end with the READY-object absence named;
  cohort two-clock lag measured over all 20 allocated rows; ranked recipe with a
  named winner first and a measurable check; branch diff vs base lists only this
  file; full suite green with its last line on the row note.

## Question

The predecessor study (fill21) audited how git12's fill19 study landed in the
2026-12-12T01:42Z wave and ranked event-triggered refill on the LANDED note first
(`studies/git12-zero-recovery-landing-1212.md:386-388`). That fill21 study then
itself landed: row t_2612120150223e79cc, squash 3f45433cf0ca, board LANDED note
2026-12-12T02:27:53Z (brief allocation for this seat), inside the 25-row wave the
burst_lander flushed between board times 2026-12-12T02:27:41Z and
2026-12-12T02:28:38Z. At the leader probe freeze **2026-12-12T02:34:33Z**, the
twenty allocated seats read OPEN=0 each (brief intent; this fill20 row is the
refill).

The question, in one line: **by what chain did git12's fill21 study land in the
wave27 batch, what is its READY->LANDED latency on each clock, was it first-try,
and what does its landing inside the wave that re-zeroed its own seat a second
time rank first for the fleet?**

Out of scope: the grounds of the still-blocked HELP rows and the 5 READY rows
awaiting verdicts at the brief freeze (cited as context only), the other 19
seats' individual chains (sibling fill20 studies own them), and the git15
PAUSED/FIX row named in the brief (evidence only, not touched).

## Evidence boundary (read before the tables)

- **In-tree verifiable (label G):** squash commit 3f45433cf0ca exists in this clone
  (`git show --stat`: 1 file, 403 insertions); its committer time
  2026-12-12T02:24:23Z (stored 2026-12-11T21:24:23-05:00); the file blob at
  3f45433cf0ca is md5-identical to HEAD (`f9711fe444c944a61fba045f107eac90` both);
  all 20 allocated cohort squash subjects name their row id; the subject file's own
  READY line (`studies/git12-zero-recovery-landing-1212.md:397-399`).
- **Brief-relayed (label B):** every board LANDED-note time including git12's
  02:27:53Z; the 25-row wave span 02:27:41Z-02:28:38Z; the probe freeze
  2026-12-12T02:34:33Z with OPEN=0 for the 20 allocated seats; the 5 READY rows
  awaiting verdicts (git1/git3/git4/git5/git6, READYs 02:11Z-02:14Z). Grep on
  2026-12-12 over this clone for `02:27:53` returns no hits; there is no
  `.superleader/` board file here.
- **Decoded from row id (label D):** t_2612120150223e79cc reads 2026-12-12T01:50:22Z
  and this row t_261212023451022c87 reads 2026-12-12T02:34:51Z under the visible
  YYMMDDHHMMSS pattern. The minting code is hub-side (not in this clone), so D
  clocks are labelled inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** the READY commit object
  8f12f77d05cd03abd1fc5edc41a206cf16dd3385 named at
  `studies/git12-zero-recovery-landing-1212.md:397` is not present in this clone
  (`git cat-file -t` on it: fatal, could not get object info), so the exact READY
  time and any branch-internal FIX round cannot be read here. SEEN/BURST/mirror
  notes for the landed row are likewise not in this clone.

## Evidence table — git12 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E0 | Prior probe freeze: 21 seats OPEN=0, git12 included; fill21 filed to restore capacity | 2026-12-12T01:49:57Z | 0 (freeze) | B: `studies/git12-zero-recovery-landing-1212.md:109-111,380-381` |
| E1 | Landed row t_2612120150223e79cc filed (id-stamped) | 2026-12-12T01:50:22Z | 25 s after E0 | D: row id; delta vs B freeze |
| E2 | READY note inside the landed file: `READY burst/t_2612120150223e79cc 8f12f77d05cd…` | READY commit time unreadable (object absent in this clone) | READY lies in (E1, E3) — bounded, not exact | G-neg: `studies/git12-zero-recovery-landing-1212.md:397-399`; `git cat-file` fatal |
| E3 | Squash commit 3f45433cf0ca on main: `SL-GOAL study git12-zero-recovery-landing-1212 [fill21] (burst agent git12, row t_2612120150223e79cc)`, 1 file, 403 insertions | 2026-12-12T02:24:23Z | 2041 s (34.0 min) after E1 | G: `git show`/`git log` 3f45433cf0ca this session |
| E4 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T02:27:53Z | 210 s after E3; 2251 s (37.5 min) after E1 | B: this row's brief, git12 allocation |
| E5 | Leader probe freeze: 20 allocated seats OPEN=0, git12 among them | 2026-12-12T02:34:33Z | 400 s (6.67 min) after E4 | B: this row's brief intent |
| E6 | This fill20 row t_261212023451022c87 filed (id-stamped) | 2026-12-12T02:34:51Z | 418 s (6.97 min) after E4; 18 s after E5 | D: this row id; deltas vs B clocks |

Chain reading: E2 -> E3 is the READY->squash leg (exact READY instant unreadable,
E2); E3 -> E4 is the lander-commit-to-board-flip leg, 210 s for this row; E4 -> E6
is the flip-to-refill leg, 418 s. No SEEN/BURST/mirror note for
t_2612120150223e79cc exists in this clone, so the chain above is the complete
in-clone chain; the missing middle notes are named in the boundary, not
reconstructed.

## Cohort table — the 20 allocated rows on two clocks (git G vs board B)

Git times are squash-committer times converted to UTC (`git log --format=%cI`
this session, window 2026-12-12T02:20:00Z-02:35:00Z); board times are the brief's
LANDED-note (done_at) times (B). Lag = board minus git, derived per row. The same
git window holds 5 further commits (git1 double-landing and the four SL-PLAN rows
for git3/git4/git5/git6, G) whose board verdict times are not in this brief's
allocation; they are counted in F4 but given no B clock here.

| # | Seat | Row id | Squash (G, UTC) | Board LANDED (B) | Lag s (derived) |
|---|---|---|---|---|---|
| 1 | git13 | t_2612120133104b2e1c | 2026-12-12T02:24:12Z | 2026-12-12T02:27:41Z | 209 |
| 2 | git21 | t_261212013315acfa7d | 2026-12-12T02:24:14Z | 2026-12-12T02:27:44Z | 210 |
| 3 | git19 | t_261212012817bcac62 | 2026-12-12T02:24:17Z | 2026-12-12T02:27:46Z | 209 |
| 4 | git28 | t_261212015033fd563a | 2026-12-12T02:24:19Z | 2026-12-12T02:27:49Z | 210 |
| 5 | git12 | t_2612120150223e79cc | 2026-12-12T02:24:23Z | 2026-12-12T02:27:53Z | 210 |
| 6 | git39 | t_261212013325768741 | 2026-12-12T02:24:25Z | 2026-12-12T02:27:55Z | 210 |
| 7 | git40 | t_261212012822560e1d | 2026-12-12T02:24:29Z | 2026-12-12T02:28:01Z | 212 |
| 8 | git31 | t_2612120133160111a6 | 2026-12-12T02:24:31Z | 2026-12-12T02:28:03Z | 212 |
| 9 | git10 | t_26121201502044166e | 2026-12-12T02:24:33Z | 2026-12-12T02:28:06Z | 213 |
| 10 | git24 | t_261212015027f9dc88 | 2026-12-12T02:24:37Z | 2026-12-12T02:28:10Z | 213 |
| 11 | git26 | t_2612120150300f31aa | 2026-12-12T02:24:38Z | 2026-12-12T02:28:12Z | 214 |
| 12 | git9 | t_2612120150196967e6 | 2026-12-12T02:24:40Z | 2026-12-12T02:28:15Z | 215 |
| 13 | git22 | t_261212015023fe51e7 | 2026-12-12T02:24:42Z | 2026-12-12T02:28:17Z | 215 |
| 14 | git29 | t_261212015035c975ec | 2026-12-12T02:24:44Z | 2026-12-12T02:28:19Z | 215 |
| 15 | git25 | t_26121201502817d7b4 | 2026-12-12T02:24:46Z | 2026-12-12T02:28:23Z | 217 |
| 16 | git27 | t_2612120150313ec2bf | 2026-12-12T02:24:49Z | 2026-12-12T02:28:26Z | 217 |
| 17 | git23 | t_2612120150252cdbb9 | 2026-12-12T02:24:52Z | 2026-12-12T02:28:28Z | 216 |
| 18 | git8 | t_2612120150172bffe5 | 2026-12-12T02:25:11Z | 2026-12-12T02:28:30Z | 199 |
| 19 | git30 | t_261212015036d91763 | 2026-12-12T02:25:18Z | 2026-12-12T02:28:36Z | 198 |
| 20 | git2 | t_2612120150105edabc | 2026-12-12T02:25:20Z | 2026-12-12T02:28:38Z | 198 |

Git span over the 20 allocated rows: 68 s
(02:24:12Z-02:25:20Z); board span: 57 s (02:27:41Z-02:28:38Z). Lag range 198-217 s,
spread 19 s; git12's 210 s sits mid-band.

## Findings

- **F1 — READY->LANDED latency is bounded, not exact, for this row.** The READY
  commit object 8f12f77d05cd is absent in-clone (E2), so the READY instant cannot
  be read. What the clocks do support: READY->squash lies in (0, 2041 s] and
  READY->board-flip in (0, 2251 s], with filed->squash = 2041 s and
  filed->board = 2251 s (E1/E3/E4). The exact READY->LANDED point latency the
  brief asks for is therefore reported as a bound with the absent object named —
  the same honest form the predecessor used for the 01:42Z wave — not as a
  reconstructed instant.
- **F2 — the squash->board leg is a tight, drifting band.** Over the 20 allocated
  rows the board flip trails the squash commit by 198-217 s (spread 19 s, derived
  per row in the cohort table). git12's leg is 210 s. The lag climbs 209->217 s
  across rows 1-17, then drops to 198-199 s for the last three (git8/git30/git2,
  whose git commits follow a 19 s gap after git23's 02:24:52Z squash, with the
  git1 and git5-plan squashes interleaved in the window). The cause of the tail
  drop is not claimed: the git span (68 s) exceeds the board span (57 s) by 11 s,
  which is the same order as the lag drift, so the two clocks are one lander pass
  read twice, not two independent events.
- **F3 — first-try on the available evidence.** The landed file carries a single
  READY line naming this row (`studies/git12-zero-recovery-landing-1212.md:397`)
  and no FIX line naming this row anywhere in-clone (`git log --grep` for the row
  id returns exactly one main commit, the squash). Under the first-try definition
  (a READY lands with no later FIX, `studies/git48-lander-first-try-rate-1210.md`),
  this landing counts first-try on in-clone + brief evidence. Caveat named, not
  hidden: a branch-internal FIX round before that READY cannot be excluded here,
  because the READY object is absent (E2).
- **F4 — squash equivalence verified for git12; cohort subjects 20/20.** The squash
  subject names row t_2612120150223e79cc and seat git12, the stat is 1 file /
  403 insertions, and the blob md5 at squash and HEAD is identical
  (`f9711fe444c944a61fba045f107eac90`). That is the house equivalence form: the
  LANDED sha (3f45433cf0ca, on main) differs from the READY sha (8f12f77d05cd, on
  the branch) exactly as a squash landing requires. All 20 allocated cohort squash
  subjects contain their brief row id (20/20 measured); the full git window holds
  25 commits, the 5 extra being git1's double-landing study and the four SL-PLAN
  rows (git3/git4/git5/git6) — git-landed in-window while their board verdicts were
  still awaited at the brief freeze (B), a two-clock fact stated, not resolved.
- **F5 — the refill recursion repeated, with a shorter cadence leg.** This is the
  second consecutive cycle in which git12's own study landed inside a wave that
  re-zeroed git12: fill19 study landed 2026-12-12T01:42:47Z -> fill21 row filed
  455 s later (predecessor E6->E8); fill21 study landed 2026-12-12T02:27:53Z ->
  this fill20 row filed 418 s later (E4->E6), via the probe at +400 s (E5). The
  probe-cadence leg shrank 455 s -> 418 s cycle over cycle, but the mechanism is
  unchanged: refill filing still waits for a probe + a filing pass after the flip,
  and the 210 s squash->board leg (F2) is spent before that clock even starts.
  Total squash->refill-row-filed for git12 this wave: 610 s to the probe (E3->E5)
  and 628 s to this row's id stamp (E3->E6) — derived, on G/B/D clocks as labelled.
- **F6 — wave shape: 25 in ~1 minute on both clocks.** Board span 57 s for the
  brief's 25-row wave (02:27:41Z-02:28:38Z, B); git span 68 s for the 20 allocated
  squashes (02:24:12Z-02:25:20Z, G), the window's full 25 commits spanning the
  same minutes. Batch landing itself is not the bottleneck this cycle: the
  measured losses are the 198-217 s commit->flip lag (F2) and the 400 s
  flip->probe leg (F5), both downstream of the squash.

## Ranked fleet lesson (first = do first)

1. **Trigger refill filing on the squash commit (G clock), in the lander pass
   itself — do this first.** The squash is in-clone verifiable the moment it
   lands (F4) and precedes the board flip by a measured 210 s for git12 (198-217 s
   cohort-wide, F2). Filing the refill row at squash time removes both downstream
   legs for this seat: the 210 s flip lag and the 400 s probe cadence (F5) —
   610 s of the 628 s squash->refill span — instead of waiting for probe + filing
   pass. Baseline to beat next wave: flip->refill 418 s and squash->refill 628 s
   for git12 (E3->E6).
2. **Fall back to triggering on the board LANDED note, never on the probe.** If a
   git-clock trigger is unavailable on the filing side, the LANDED note (B) still
   cuts the 400 s flip->probe leg (F5) and keeps the 210 s lag as a known,
   measured cost. This is the predecessor study's winner restated on this wave's
   numbers; it ranks second only because option 1 removes strictly more of the
   measured span.
3. **Make the READY commit reachable (push the branch ref) so READY->LANDED is
   exact, not bounded.** F1's bound exists solely because the READY object
   8f12f77d05cd is absent in-clone. One-push reachability converts every future
   wave's READY->LANDED latency from a (filed, squash) interval into a point
   measurement, and makes F3's first-try reading branch-verifiable instead of
   in-clone-only. This removes no latency; it removes the named ignorance —
   do it alongside option 1, not instead of it.
4. **Do not pre-file refill rows before the landing verdict.** Pre-filing could
   compress the 418 s leg toward zero, but at this freeze 5 READY rows still
   awaited verdicts (B) and git5's is a round-2 FIX recovery — a pre-filed refill
   against an unverdicted landing risks duplicate seats chasing a row that may
   yet be FIXed back. The measured saving (<=418 s) does not pay for duplicate-seat
   cleanup risk on this evidence.
5. **Probe-cadence refill (status quo) — last.** It produced the observed 455 s
   (previous wave) and 418 s (this wave) flip->refill legs (F5). Keep it only as
   the safety net under options 1-2, never as the trigger.

Measurable check for the next wave (same clocks, same labels): squash->refill-row
filed for git12 drops from 628 s toward the squash->flip lag alone (<=217 s cohort
band, F2) under option 1, or flip->refill drops from 418 s toward one filing pass
under option 2; READY->LANDED reports a point value (not a bound) under option 3;
no seat is filed twice under option 4's rejection. A lag outside the 198-217 s
band, or a flip->refill leg still >=400 s, is reported as the trigger not landing,
not hidden.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-12). Tool sources
are dated within 60 days; proven math above is flagged and excluded from this count.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: this row's fill20 brief — LANDED times for the 20 seats, 25-row wave, 02:34:33Z probe, verdict-pending READYs | 2026-12-12 | row t_261212023451022c87 brief (hub, quoted in E4-E5 and the cohort table) | tool | Every B-labelled clock; the question itself |
| S2 | tool: predecessor fill21 study (this seat) — READY line, prior-wave chain, refill winner | 2026-12-12 | `studies/git12-zero-recovery-landing-1212.md:1-16,109-134,374-399` | tool | E0-E2; F3/F5 recursion; criteria reuse |
| S3 | tool: cohort squash commits on main — committer times, subjects, stats, blob identity | 2026-12-12 | `git log`/`git show` 3f45433cf0ca + 19 sibling shas (cohort table) | tool | E3; F2 two-clock lag; F4 equivalence |
| S4 | tool: fill19/fill27 landed-rate study — two-clock git-vs-board lag method | 2026-12-12 | `studies/fill19-fill27-landed-rate-1212.md` | tool | Method for F2/cohort table |
| S5 | tool: 01:26Z wave audit — prior burst_lander wave form | 2026-12-12 | `studies/wave-landing-0126-audit-1212.md` | tool | Wave-shape context F6 |
| S6 | tool: lander wave batching study — batching rule and clock shift | 2026-12-11 | `studies/lander-wave-batching-1210.md` | tool | F2/F6 reading |
| S7 | tool: done-taxonomy study — LANDED-note semantics, squash sha normal case | 2026-12-11 | `studies/done-taxonomy-1210.md` | tool | F4 reading |
| S8 | tool: READY-to-LANDED latency study — latency bounds form | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | tool | F1 bound form |
| S9 | tool: lander first-try-rate study — first-try definition | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | tool | F3 definition |

Dated sources inside thresholds: S1-S9 = 9 sources (S1-S5 dated 2026-12-12; S6-S7
2026-12-11; S8-S9 2026-12-10).

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave27-landing-1212.md` (must be >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git12-wave27-landing-1212.md` (exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only `studies/git12-wave27-landing-1212.md` added by this row (pre-existing harness `opencode.json` edit excluded, see Scope note)

## Row note (for row t_261212023451022c87)

- Stand-down (done-when 0): checked 2026-12-12 on base a6c08562fa2b — target file
  absent, no `studies/*wave27*` file in clone; no sibling landing stands this row down.
- Chain: id-filed 2026-12-12T01:50:22Z (D) -> READY 8f12f77d05cd… (object absent
  in-clone, bounded filed<squash) -> squash 3f45433cf0ca 2026-12-12T02:24:23Z (G,
  2041 s after id) -> board flip 2026-12-12T02:27:53Z (B, lag 210 s) -> probe
  OPEN=0 2026-12-12T02:34:33Z (B) -> this refill row 2026-12-12T02:34:51Z (D).
- First-try: yes on in-clone + brief evidence (single READY line, no later FIX
  naming this row; branch-internal caveat named, F3).
- Squash equivalence: verified for git12 (subject + 1-file stat + md5-identical
  blob 3f45433cf0ca vs HEAD); cohort subjects 20/20 name their row ids; git window
  holds 25 commits (F4).
- Winner: trigger refill filing on the squash commit in the lander pass (ranked
  lesson 1) — removes the 210 s flip lag and the 400 s probe leg (610 s of the
  628 s squash->refill span); baseline to beat next wave: flip->refill 418 s,
  squash->refill 628 s (F5).
- CHECK outputs (checker sub-agent run, 2026-12-12): brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave27-landing-1212.md` -> 79,
  exit 0; freshness -> `dated=13 oldest=2026-12-10 reference=2026-12-12`, exit 0,
  no STALE; `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed, exit 0
  (last line: `5069 passed, 4 skipped, 309 xfailed in 115.51s (0:01:55)`);
  adversarial spot-checks (3f45433c stat, md5 equivalence, absent READY object)
  all match this file.

READY burst/t_261212023451022c87 f62736b3ce5f01bb8b5c05f8d58e120bd001ff51
(The sha above is this study's first commit on the branch; this READY line lands
in the follow-up commit, the predecessor precedent.)

## FILES

studies/git12-wave27-landing-1212.md (new, this file only)
