# git12 wave28 landing: the wave27 study landed mid-wave at 03:13:52Z — third refill recursion, shorter probe leg

Row: t_2612120316244d1f68 (SL-GOAL study, git12, fill15 / cycle130 replacements). Slug: `git12-wave28-landing-1212`.
Study date: 2026-12-12. Seat: git12.
Just-landed row audited: t_261212023451022c87 (`studies/git12-wave27-landing-1212.md`), board done 2026-12-12T03:13:52Z.

Date: 2026-12-12
Evidence freeze: 2026-12-12T04:03:30Z (git measured this session on HEAD a6574fd07902; brief freezes below).
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before the
study date); method sources after 2024-12-12 (2 years); proven math flagged any age
and not counted in the dated tally. An exactly-at-threshold date is fresh.

FILES: studies/git12-wave28-landing-1212.md (new; nothing else changed by this row)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree,
present before this row's first edit and not row work (precedent
`studies/git12-wave27-landing-1212.md:15-21`); it is neither committed nor
reverted here. After this row's commits the branch diff vs base lists exactly one
path, this file. The ~35 READY rows still awaiting verdicts at the brief freeze
(READYs 2026-12-12T03:01Z-03:11Z, labelled B below), the claimed-stuck Fill3 rows,
the git15 pause/FIX evidence row, and the separate HELP-blocked rows are context
only — not touched by this row.

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study answering one question end to end: git12's own wave27 study
  `studies/git12-wave27-landing-1212.md` (row t_261212023451022c87) LANDED at
  board time 2026-12-12T03:13:52Z inside the 25-row burst_lander wave of
  03:13:17Z-03:14:30Z — audit its full chain (row id -> READY -> squash -> board
  LANDED flip), bound READY->LANDED latency on stated clocks, say whether the
  landing was first-try on the available evidence, verify the squash equivalence
  myself, and rank the fleet lesson. Done-when: evidence table with row ids +
  timestamps + the LANDED (squash) sha; >=5 dated sources inside thresholds; a
  ranked conclusion with the first step first; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave28-landing-1212.md` >= 5;
  freshness check exit 0; `git status` shows only this file added by this row.
  Stand-down (done-when 0): target file absent on this base and this seat's slug
  absent from `studies/` (checked 2026-12-12 before any edit), so no sibling
  landing stands this row down.
- BEST: reuse-after-audit, then measure only the gap. Read first (all in-tree):
  `studies/git12-wave27-landing-1212.md` (2026-12-12, this seat's wave27 study —
  owns the subject row's READY line, the two-clock lag method, and the previous
  cycle's 418 s flip->refill baseline);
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
- DATA: measured on this base (HEAD a6574fd07902, branch
  burst/t_2612120316244d1f68) at freeze 2026-12-12T04:03:30Z before any edit:
  target file absent; subject squash commit 67fb637df6f9 present in-clone
  (committer 2026-12-12T03:10:20Z, stored 2026-12-11T22:10:20-05:00; subject names
  row t_261212023451022c87, 1 file, 341 insertions, parent 62a0031befef; md5 of
  `studies/git12-wave27-landing-1212.md` identical at the squash and at HEAD:
  32b30ca320ab6dbc0b7fccb490f7ae4d both); all 15 allocated cohort squash subjects
  contain their brief row id (15/15, `git log` this session); the git window
  2026-12-12T03:09:23Z-03:11:07Z holds 25 commits on main. Board LANDED times and
  the 2026-12-12T03:16:09Z probe are brief-relayed (label B) — no board file
  exists in this clone (`.superleader/` absent, `.gitignore:7-8`). Row-id
  embedded times are decoded-from-id (label D: the id mint pattern `t_` +
  YYMMDDHHMMSS + hex suffix is hub-side, not in this clone, so D clocks are an
  inference cross-checked against G/B clocks, never the sole support for a
  finding). All deltas are stdlib `datetime` subtractions run this session.
- PLAN: (1) state the evidence boundary with clock labels G/B/D; (2) git12 chain
  evidence table; (3) 15-row allocated cohort table from git committer times vs
  brief board times (two-clock audit); (4) findings on latency bounds, first-try
  status, squash equivalence, wave shape, and the refill recursion; (5) ranked
  options for the fleet lesson, winner first; (6) checker sub-agent re-runs the
  brief CHECK, freshness and full suite; (7) hold each DONE-10/10 line against
  the file. No code is written on this row.
- DONE-10/10: file exists non-empty; brief CHECK count >= 5; >=5 dated sources
  inside thresholds (`python3 tools/study_freshness_check.py --today 2026-12-12`
  exit 0); git12 chain addressed end to end with the READY-object absence named;
  cohort two-clock lag measured over all 15 allocated rows; ranked recipe with a
  named winner first and a measurable check; branch diff vs base lists only this
  file; full suite green with its last line on the row note.

## Question

The predecessor study (wave27) audited how git12's fill21 study landed in the
2026-12-12T02:27Z wave and ranked event-triggered refill on the squash commit
first (`studies/git12-wave27-landing-1212.md:242-251`). That wave27 study then
itself landed: row t_261212023451022c87, squash 67fb637df6f9, board LANDED note
2026-12-12T03:13:52Z (brief allocation for this seat), inside the 25-row wave the
burst_lander flushed between board times 2026-12-12T03:13:17Z and
2026-12-12T03:14:30Z (73 s, B). At the leader probe freeze **2026-12-12T03:16:09Z**,
the fifteen allocated seats read OPEN=0 each (brief intent; this fill15 row is
the refill).

The question, in one line: **by what chain did git12's wave27 study land in the
wave28 batch, what is its READY->LANDED latency on each clock, was it first-try,
and what does its landing inside the wave that re-zeroed its own seat a third
time rank first for the fleet?**

Out of scope: the grounds of the still-blocked HELP rows and the ~35 READY rows
awaiting verdicts at the brief freeze (cited as context only), the other 14
seats' individual chains (sibling fill15 studies own them), and the git15
PAUSED/FIX row named in the brief (evidence only, not touched).

## Evidence boundary (read before the tables)

- **In-tree verifiable (label G):** squash commit 67fb637df6f9 exists in this clone
  (`git show --stat`: 1 file, 341 insertions); its committer time
  2026-12-12T03:10:20Z (stored 2026-12-11T22:10:20-05:00); the file blob at
  67fb637df6f9 is md5-identical to HEAD (`32b30ca320ab6dbc0b7fccb490f7ae4d` both);
  all 15 allocated cohort squash subjects name their row id; the subject file's
  own READY line (`studies/git12-wave27-landing-1212.md:335`).
- **Brief-relayed (label B):** every board LANDED-note time including git12's
  03:13:52Z; the 25-row wave span 03:13:17Z-03:14:30Z (73 s); the probe freeze
  2026-12-12T03:16:09Z with OPEN=0 for the 15 allocated seats; the ~35 READY rows
  awaiting verdicts (READYs 03:01Z-03:11Z). No `.superleader/` board file exists
  in this clone, so no B clock is in-tree verifiable here.
- **Decoded from row id (label D):** t_261212023451022c87 reads 2026-12-12T02:34:51Z
  and this row t_2612120316244d1f68 reads 2026-12-12T03:16:24Z under the visible
  YYMMDDHHMMSS pattern. The minting code is hub-side (not in this clone), so D
  clocks are labelled inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** the READY commit object
  f62736b3ce5f01bb8b5c05f8d58e120bd001ff51 named at
  `studies/git12-wave27-landing-1212.md:335` is not present in this clone
  (`git show` on it: fatal, bad object), so the exact READY time and any
  branch-internal FIX round cannot be read here. SEEN/BURST/mirror notes for the
  landed row are likewise not in this clone.

## Evidence table — git12 chain, row id to re-zero (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E0 | Prior probe freeze: 20 seats OPEN=0, git12 included; fill20 row filed to restore capacity | 2026-12-12T02:34:33Z | 0 (freeze) | B: `studies/git12-wave27-landing-1212.md:142` |
| E1 | Landed row t_261212023451022c87 filed (id-stamped) | 2026-12-12T02:34:51Z | 18 s after E0 | D: row id; delta vs B freeze |
| E2 | READY note inside the landed file: `READY burst/t_261212023451022c87 f62736b3ce5f…` | READY commit time unreadable (object absent in this clone) | READY lies in (E1, E3) — bounded, not exact | G-neg: `studies/git12-wave27-landing-1212.md:335`; `git show` fatal |
| E3 | Squash commit 67fb637df6f9 on main: `SL-GOAL study git12-wave27-landing-1212 [fill20] (burst agent git12, row t_261212023451022c87)`, 1 file, 341 insertions | 2026-12-12T03:10:20Z | 2129 s (35.5 min) after E1 | G: `git show`/`git log` 67fb637df6f9 this session |
| E4 | Board LANDED flip for the row (done_at per brief allocation) | 2026-12-12T03:13:52Z | 212 s after E3; 2341 s (39.0 min) after E1 | B: this row's brief, git12 allocation |
| E5 | Leader probe freeze: 15 allocated seats OPEN=0, git12 among them | 2026-12-12T03:16:09Z | 137 s (2.28 min) after E4; 349 s after E3 | B: this row's brief intent |
| E6 | This fill15 row t_2612120316244d1f68 filed (id-stamped) | 2026-12-12T03:16:24Z | 152 s after E4; 15 s after E5; 364 s after E3 | D: this row id; deltas vs B/G clocks |

Chain reading: E2 -> E3 is the READY->squash leg (exact READY instant unreadable,
E2); E3 -> E4 is the lander-commit-to-board-flip leg, 212 s for this row; E4 -> E5
is the flip-to-probe leg, 137 s; E5 -> E6 is the probe-to-refill leg, 15 s. No
SEEN/BURST/mirror note for t_261212023451022c87 exists in this clone, so the chain
above is the complete in-clone chain; the missing middle notes are named in the
boundary, not reconstructed.

## Cohort table — the 15 allocated rows on two clocks (git G vs board B)

Git times are squash-committer times converted to UTC (`git log --format=%cI`
this session, window 2026-12-12T03:09:23Z-03:11:07Z); board times are the brief's
LANDED-note (done_at) times (B), sorted ascending. Lag = board minus git,
derived per row. The same git window holds 25 commits in total (G); the other
10 are outside this brief's 15-seat allocation and are counted in F6 but given
no B clock here. git18's squash is e9545e9c2a6d (03:09:55Z) — a later
wave28-audit commit referencing its row id exists on other refs and is not its
squash, so the in-window commit is the one tabled.

| # | Seat | Row id | Squash (G, UTC) | Board LANDED (B) | Lag s (derived) |
|---|---|---|---|---|---|
| 1 | git11 | t_2612120224160f85e2 | 2026-12-12T03:09:23Z | 2026-12-12T03:13:17Z | 234 |
| 2 | git16 | t_2612120224217cc2f8 | 2026-12-12T03:09:48Z | 2026-12-12T03:13:24Z | 216 |
| 3 | git18 | t_2612120224244b9b43 | 2026-12-12T03:09:55Z | 2026-12-12T03:13:32Z | 217 |
| 4 | git20 | t_261212022425b803cc | 2026-12-12T03:10:09Z | 2026-12-12T03:13:35Z | 206 |
| 5 | git41 | t_261212022438ed1223 | 2026-12-12T03:10:12Z | 2026-12-12T03:13:38Z | 206 |
| 6 | git9 | t_2612120234488a3edf | 2026-12-12T03:10:15Z | 2026-12-12T03:13:40Z | 205 |
| 7 | git12 | t_261212023451022c87 | 2026-12-12T03:10:20Z | 2026-12-12T03:13:52Z | 212 |
| 8 | git44 | t_261212022443c31075 | 2026-12-12T03:10:24Z | 2026-12-12T03:14:00Z | 216 |
| 9 | git10 | t_2612120234508c2765 | 2026-12-12T03:10:26Z | 2026-12-12T03:14:02Z | 216 |
| 10 | git42 | t_261212022440f2a8fe | 2026-12-12T03:10:32Z | 2026-12-12T03:14:07Z | 215 |
| 11 | git45 | t_261212022445aec881 | 2026-12-12T03:10:34Z | 2026-12-12T03:14:11Z | 217 |
| 12 | git19 | t_261212023455e7c33a | 2026-12-12T03:10:52Z | 2026-12-12T03:14:17Z | 205 |
| 13 | git48 | t_2612120224504bbed9 | 2026-12-12T03:10:59Z | 2026-12-12T03:14:20Z | 201 |
| 14 | git17 | t_261212022422cefcd8 | 2026-12-12T03:11:01Z | 2026-12-12T03:14:22Z | 201 |
| 15 | git47 | t_261212022448f0ee3d | 2026-12-12T03:11:05Z | 2026-12-12T03:14:28Z | 203 |

Git span over the 15 allocated rows: 102 s
(03:09:23Z-03:11:05Z); board span: 71 s (03:13:17Z-03:14:28Z). Lag range 201-234 s,
spread 33 s; git12's 212 s sits mid-band. Excluding the first flip (git11, 234 s),
the range is 201-217 s, spread 16 s.

## Findings

- **F1 — READY->LANDED latency is bounded, not exact, for this row.** The READY
  commit object f62736b3ce5f is absent in-clone (E2), so the READY instant cannot
  be read. What the clocks do support: READY->squash lies in (0, 2129 s] and
  READY->board-flip in (0, 2341 s], with filed->squash = 2129 s and
  filed->board = 2341 s (E1/E3/E4). The exact READY->LANDED point latency the
  brief asks for is therefore reported as a bound with the absent object named —
  the same honest form the predecessor used for the 02:27Z wave — not as a
  reconstructed instant.
- **F2 — the squash->board leg held its band, with a wider first-flip tail.** Over
  the 15 allocated rows the board flip trails the squash commit by 201-234 s
  (spread 33 s, derived per row in the cohort table); excluding git11's first
  flip at 234 s the band is 201-217 s (spread 16 s), inside the previous wave's
  198-217 s band (`studies/git12-wave27-landing-1212.md:184-186`). git12's leg is
  212 s. The git span (102 s) exceeds the board span (71 s) by 31 s, consistent
  with the same two-clocks-one-lander-pass reading as the predecessor: the board
  flips are compressed relative to the squash commits they follow.
- **F3 — first-try on the available evidence.** The landed file carries a single
  READY line naming this row (`studies/git12-wave27-landing-1212.md:335`) and no
  FIX line naming this row anywhere in-clone (`git log --grep` for the row id
  returns exactly one commit on HEAD ancestry, the squash). Under the first-try
  definition (a READY lands with no later FIX, `studies/git48-lander-first-try-rate-1210.md`),
  this landing counts first-try on in-clone + brief evidence. Caveat named, not
  hidden: a branch-internal FIX round before that READY cannot be excluded here,
  because the READY object is absent (E2).
- **F4 — squash equivalence verified for git12; cohort subjects 15/15.** The squash
  subject names row t_261212023451022c87 and seat git12, the stat is 1 file /
  341 insertions, and the blob md5 at squash and HEAD is identical
  (`32b30ca320ab6dbc0b7fccb490f7ae4d`). That is the house equivalence form: the
  LANDED sha (67fb637df6f9, on main) differs from the READY sha (f62736b3ce5f, on
  the branch) exactly as a squash landing requires. All 15 allocated cohort
  squash subjects contain their brief row id (15/15 measured); the full git
  window holds 25 commits, matching the brief's 25-row wave (B) — the 10
  non-allocated squashes are git-landed in-window and are not this brief's seats.
- **F5 — the refill recursion repeated a third time, but the probe leg shrank
  sharply.** This is the third consecutive cycle in which git12's own study
  landed inside a wave that re-zeroed git12: fill19 study landed
  2026-12-12T01:42:47Z -> fill21 row filed 455 s later; fill21 study landed
  2026-12-12T02:27:53Z -> fill20 row filed 418 s later (flip->probe 400 s,
  probe->filing 18 s); fill20/wave27 study landed 2026-12-12T03:13:52Z -> this
  fill15 row filed 152 s later (flip->probe 137 s at E5, probe->filing 15 s at
  E6). The flip->refill leg fell 418 s -> 152 s (-266 s, -64%) cycle over cycle,
  driven almost entirely by the probe leg (400 s -> 137 s); the probe->filing
  leg is unchanged in kind (18 s -> 15 s). Total squash->refill-row-filed for
  git12 this wave: 364 s (E3->E6), vs 628 s last wave — but 364 s is still spent
  after the squash before the seat is refilled, of which the 212 s flip lag
  (F2) is the largest single leg.
- **F6 — wave shape: 25 in 73 s on the board clock, 25 in 104 s on the git clock.**
  Board span 73 s for the brief's 25-row wave (03:13:17Z-03:14:30Z, B); git span
  104 s for the window's 25 commits (03:09:23Z-03:11:07Z, G); the 15 allocated
  rows alone span 102 s git / 71 s board. Batch landing itself is not the
  bottleneck this cycle either: the measured losses are the 201-234 s
  commit->flip lag (F2) and the 137 s flip->probe leg (F5), both downstream of
  the squash.

## Ranked fleet lesson (first = do first)

1. **Trigger refill filing on the squash commit (G clock), in the lander pass
   itself — do this first.** The squash is in-clone verifiable the moment it
   lands (F4) and precedes the board flip by a measured 212 s for git12
   (201-217 s cohort band excluding the first flip, F2). Filing the refill row
   at squash time removes all 364 s of the squash->refill span (F5): the 212 s
   flip lag, the 137 s probe leg, and the 15 s filing pass. The probe leg has
   already shrunk on its own (400 s -> 137 s, F5), which proves the remaining
   212 s flip lag is now the dominant term — and it is the term only a
   squash-clock trigger removes. Baseline to beat next wave: flip->refill
   152 s and squash->refill 364 s for git12 (E3->E6).
2. **Fall back to triggering on the board LANDED note, never on the probe.** If a
   git-clock trigger is unavailable on the filing side, the LANDED note (B)
   still cuts the 137 s flip->probe leg (F5) and keeps the 212 s lag as a known,
   measured cost. This ranks second only because option 1 removes strictly more
   of the measured span.
3. **Make the READY commit reachable (push the branch ref) so READY->LANDED is
   exact, not bounded.** F1's bound exists solely because the READY object
   f62736b3ce5f is absent in-clone, for the third consecutive git12 wave. One-push
   reachability converts every future wave's READY->LANDED latency from a
   (filed, squash) interval into a point measurement, and makes F3's first-try
   reading branch-verifiable instead of in-clone-only. This removes no latency;
   it removes the named ignorance — do it alongside option 1, not instead of it.
4. **Do not pre-file refill rows before the landing verdict.** Pre-filing could
   compress the 152 s leg toward zero, but at this freeze ~35 READY rows still
   awaited verdicts (B, READYs 03:01Z-03:11Z) — a pre-filed refill against an
   unverdicted landing risks duplicate seats chasing a row that may yet be FIXed
   back. The measured saving (<=152 s, and falling per F5) does not pay for
   duplicate-seat cleanup risk on this evidence.
5. **Probe-cadence refill (status quo) — last.** It produced 455 s, then 418 s,
   then 152 s flip->refill legs across three waves (F5): improving, but still
   gated on a probe running after the flip. Keep it only as the safety net under
   options 1-2, never as the trigger.

Measurable check for the next wave (same clocks, same labels): squash->refill-row
filed for git12 drops from 364 s toward one filing pass under option 1, or
flip->refill drops from 152 s toward one filing pass under option 2;
READY->LANDED reports a point value (not a bound) under option 3; no seat is
filed twice under option 4's rejection. A squash->board lag outside the
201-217 s band (excluding the first flip), or a flip->refill leg still >=137 s
(the current probe leg alone), is reported as the trigger not landing, not hidden.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-12). Tool sources
are dated within 60 days; proven math above is flagged and excluded from this count.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: this row's fill15 brief — LANDED times for the 15 seats, 25-row wave, 03:16:09Z probe, verdict-pending READYs | 2026-12-12 | row t_2612120316244d1f68 brief (hub, quoted in E4-E5 and the cohort table) | tool | Every B-labelled clock; the question itself |
| S2 | tool: predecessor wave27 study (this seat) — READY line, prior-wave chain, 418 s baseline, ranked winner | 2026-12-12 | `studies/git12-wave27-landing-1212.md:1-21,133-186,227-251,335` | tool | E0-E2; F3/F5 recursion; criteria reuse |
| S3 | tool: cohort squash commits on main — committer times, subjects, stats, blob identity | 2026-12-12 | `git log`/`git show` 67fb637df6f9 + 14 sibling shas (cohort table) | tool | E3; F2 two-clock lag; F4 equivalence |
| S4 | tool: fill19/fill27 landed-rate study — two-clock git-vs-board lag method | 2026-12-12 | `studies/fill19-fill27-landed-rate-1212.md` | tool | Method for F2/cohort table |
| S5 | tool: 01:26Z wave audit — prior burst_lander wave form | 2026-12-12 | `studies/wave-landing-0126-audit-1212.md` | tool | Wave-shape context F6 |
| S6 | tool: lander wave batching study — batching rule and clock shift | 2026-12-11 | `studies/lander-wave-batching-1210.md` | tool | F2/F6 reading |
| S7 | tool: done-taxonomy study — LANDED-note semantics, squash sha normal case | 2026-12-11 | `studies/done-taxonomy-1210.md` | tool | F4 reading |
| S8 | tool: READY-to-LANDED latency study — latency bounds form | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | tool | F1 bound form |
| S9 | tool: lander first-try-rate study — first-try definition | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | tool | F3 definition |

Dated sources inside thresholds: S1-S9 = 9 sources (S1-S5 dated 2026-12-12; S6-S7
2026-12-11; S8-S9 2026-12-10).

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave28-landing-1212.md` (must be >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git12-wave28-landing-1212.md` (exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only `studies/git12-wave28-landing-1212.md` added by this row (pre-existing harness `opencode.json` edit excluded, see Scope note)

## Row note (for row t_2612120316244d1f68)

- Stand-down (done-when 0): checked 2026-12-12 on base a6574fd07902 — target
  file absent in `studies/`; no sibling landing stands this row down.
- Chain: id-filed 2026-12-12T02:34:51Z (D) -> READY f62736b3ce5f… (object absent
  in-clone, bounded filed<squash) -> squash 67fb637df6f9 2026-12-12T03:10:20Z (G,
  2129 s after id) -> board flip 2026-12-12T03:13:52Z (B, lag 212 s) -> probe
  OPEN=0 2026-12-12T03:16:09Z (B) -> this refill row 2026-12-12T03:16:24Z (D).
- First-try: yes on in-clone + brief evidence (single READY line, no later FIX
  naming this row; branch-internal caveat named, F3).
- Squash equivalence: verified for git12 (subject + 1-file stat + md5-identical
  blob 67fb637df6f9 vs HEAD); cohort subjects 15/15 name their row ids; git
  window holds 25 commits (F4).
- Winner: trigger refill filing on the squash commit in the lander pass (ranked
  lesson 1) — removes the full 364 s squash->refill span (212 s flip lag + 137 s
  probe leg + 15 s filing pass, F5); baseline to beat next wave: flip->refill
  152 s, squash->refill 364 s (F5).
- CHECK outputs (checker sub-agent run, 2026-12-12): brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave28-landing-1212.md` -> 74,
  exit 0; freshness -> `dated=13 oldest=2026-12-10 reference=2026-12-12`, exit 0,
  no STALE; `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed, exit 0
  (last line: `5069 passed, 4 skipped, 309 xfailed in 72.49s (0:01:12)`);
  adversarial spot-checks (67fb637d subject/time, md5 equivalence, single
  HEAD-ancestry grep hit, absent READY object) all match this file.

READY burst/t_2612120316244d1f68 0c8d8600a605c5783dc6a4308f9b391d98aaa19a
(The sha above is this study's first commit on the branch; this READY line lands
in the follow-up commit, the predecessor precedent.)

## FILES

studies/git12-wave28-landing-1212.md (new, this file only)
