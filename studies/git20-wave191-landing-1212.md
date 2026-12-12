# Wave-191 landing at 14:27:52Z: git20's F-c13 row `t_26121214004918acb2` — squash `f7c85d5` is 4th of 14 git commits, lands rule-14 reword #15 on a file a 5-test pin already covers, and the row's own FIRST-GO note survives inside the payload

Slug: `studies/git20-wave191-landing-1212.md` · Study date: 2026-12-12 · Seat: git20 ·
Subject row: `t_26121214004918acb2` (git20, `SL-F F-c13: one goal has one source, and every
page reads it there`; board done 2026-12-12T14:27:52Z per this row's brief) ·
This row: `t_2612121436534127a1` (git20, SL-GOAL study fill12 / cycle191 replacements).

Freeze times, each stated on the line that uses it (never smoothed):
brief-relayed chain 2026-12-12T14:27:44Z-14:28:28Z (14-row wave flip window) with the
subject's flip 2026-12-12T14:27:52Z and the leader probe 2026-12-12T14:35:58Z (OPEN=0 for
git20); git-measured landed squash 2026-12-12T14:25:12Z (committer, written
`2026-12-12T09:25:12-05:00`); row-id decoded filing 2026-12-12T14:00:49Z; repo freeze in
this worktree HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` = `origin/main`, wall-clock
freeze 2026-12-12T16:28:49Z UTC (`date -u`, measured this session). The board is not in
this clone, so no board clock is recomputed here.

Stand-down (Done-when 0): `studies/git20-wave191-landing-1212.md` was absent at build
start — a direct path check returned no such file, `glob studies/*wave191*` had no hit,
and `git log --all --diff-filter=A` on that exact path returned no commit — so no
sibling row landed this slug first and nothing is stood down. A grep of the whole
worktree for `wave191` returned no other file, and the 10 existing `*fill12*` studies
(`git24-fill12first-landing-1212.md` and nine siblings) are named for an earlier
cycle's fill12 cohort — `studies/git24-fill12first-landing-1212.md` carries
SL-GOAL fill21 / cycle121 — a checked name collision, not an overlap. Nothing is
stood down.

## STUDY note (FIRST-GO, written before this file's first edit)

- ASKS: audit git20's just-landed row `t_26121214004918acb2` end to end on labelled
  clocks — filing -> claim/SEEN -> branch commit -> READY (at/by/sha) -> squash ->
  board LANDED note — with the exact LANDED sha, READY->LANDED as a point value where
  evidence supplies READY, a first-try vs FIX verdict, squash equivalence, any
  brief-404/mirror leg, >=5 dated sources inside thresholds, and a ranked fleet lesson
  (first = do first). One new file only: this slug.
- BEST: reuse-after-audit of the landed predecessors that already fix the method —
  `studies/git7-wave196-landing-1212.md` (labelled clocks, tree-not-sha equivalence,
  the point-value READY->LANDED), `studies/git20-wave174-landing-1212.md` (same seat,
  same wave-family shape: tier discipline, PASS-ID vs PASS-EQUIV, the unrelayed hub
  slot, wave-position enumeration), and `studies/git1-double-landing-1212.md` (git
  committer clock kept apart from board `done_at`; the earlier C13 landing on this same
  payload file). What no prior file holds: this row's payload embeds its own FIRST-GO
  STUDY note as an HTML comment, so the note that is normally hub-side only survives
  git-reachable at HEAD; and the payload file carries 15 C13-titled commits, so this
  row is reword #15 of one rule that a 5-test pin already covers. Those two facts are
  the gap this file owns.
- DATA (all measured 2026-12-12 in this clone at HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`,
  unless labelled B): landed squash `f7c85d5392c6d6ec4ca2c9d4a2dcf0842053762a`, committer
  `2026-12-12T09:25:12-05:00` (= 14:25:12Z), author = committer = the lander bot
  identity (no seat name, unlike a builder-authored branch head), parent
  `b5d8fbcea7eb47310a63c933f1418949e1fcfa4b` (git1's wave178
  study), tree `3a6641e0d6d0abae67267a42ffe2cd278fd21492`, 1 file +11/-2
  (`skills/superleader/references/memory-playbook.md`), blob `9ed158a146a4c7c1d488d6b7b1dba8e828b2f78d`,
  ancestor of HEAD, blob byte-identical at commit and at HEAD. Exactly one commit in
  `git log --all --grep=t_26121214004918acb2` names the row, so no builder head is
  reachable. The 14-commit wave chain `11e01dc7f2f4af3898da46eb2318734d987d1285..5dba3be`
  is linear, parent of `5e60a9f` is `11e01dc` (2026-12-12T14:15:57Z). Payload file
  history: 23 commits, 15 C13-titled (git4 9, git1 2, git3 2, git20 1, git37 1), 4
  SL-F CHECK. Pin test `tests/audit/test_memory_playbook_c13.py` 5 passed at HEAD.
  Brief (B): wave window 14:27:44Z-14:28:28Z, 14 rows, 12 seats zeroed, 13 of 14
  `done_at` relayed, probe 14:35:58Z OPEN=0, scoped landed >=848 (cycle191). Claim
  instant and note texts are absent from the clone and stay bounded, never invented.
- PLAN: (1) stand-down check (done); (2) evidence table with a provenance tier per cell
  (B brief-relayed / G git-measured / D derived); (3) recompute every interval with
  stdlib `datetime`; (4) replay all 14 wave commits in git order against the 13 relayed
  hub seconds and grade each note-chain leg; (5) read what the landed diff actually
  changed and whether the pin covers it; (6) first-try and brief-404 verdicts as far as
  evidence reaches; (7) ranked fleet lessons, winner first; (8) checker sub-agent runs
  the brief CHECK, the freshness tool and the full suite, and its output is recorded
  below.
- DONE-10/10: evidence table carrying the row id, timestamps, READY bound and LANDED
  sha with freeze times stated; READY->LANDED reported honestly as an interval whose
  second leg is not in clone, with the derived bound stated; first-try/FIX and
  mirror-lag verdicts stated as far as evidence reaches; >=5 dated sources inside
  thresholds (freshness exit 0); ranked conclusion with the winner first; `git status`
  shows only this one studies file added by this row (the `opencode.json` harness edit
  is pre-existing, left uncommitted, per landed precedent); full
  `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git20's subject row flipped done at 2026-12-12T14:27:52Z, 8 min 06 s before the
14:35:58Z probe that found OPEN=0 for git20, inside a 14-row, 44-second wave whose git
squashes all landed inside a 52-second window 115 s earlier. Which chain legs are
repo-provable, what is the READY->LANDED latency, was the landing first-try, what does
the landed diff actually change, and what is the one fleet rule this single row
supports?

Answer the stamps force: the landed squash is git-ancestor-clean and its payload
persists byte-for-byte at HEAD (F1); READY->LANDED has no computable second because
no builder head and no READY instant survive, so it is stated as a bound only (F2); the
row is first-try-in-evidence with one squash and no relayed FIX (F3); the landed diff
is reword #15 of rule 14 on a file a 5-test pin already covers, and it is the row's own
FIRST-GO note that lands inside the payload (F4); and the wave is 11-of-14 audits of
earlier landings, which this row continues (F5).

## Evidence boundary (read before the tables)

- **Git-measured (label G)** — read from commit objects in this clone, 2026-12-12 at
  HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` = `origin/main`: the squash's sha,
  subject, parent, tree, committer time, stats and blob; its ancestry; the 14-commit
  wave chain; every local and remote ref; the payload file's history; the pin test run.
- **Brief-relayed (label B)** — this row's fill12 brief (row
  `t_2612121436534127a1`): the 14-row wave window 2026-12-12T14:27:44Z-14:28:28Z, the
  13 relayed `done_at` seconds (subject 14:27:52Z), the leader probe 14:35:58Z OPEN=0
  for git20, scoped landed >=848 (cycle191), and the other-open-rows context. No board
  file in this clone carries them (`.gitignore:7-8` excludes `.superleader/`), so they
  are quoted, never recomputed.
- **Derived from the row id (label D)** — the first 12 digits as YYMMDDHHMMSS UTC:
  subject filed 2026-12-12T14:00:49Z; this refill row filed 2026-12-12T14:36:53Z. The
  encoding was validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`. Intervals are recomputed with
  stdlib `datetime` and labelled per leg.
- **Gate-coded (label G-code)** — `superleader/land_gate.py:110-159` requires a SEEN
  note before the newest READY, no FIX after it, and the READY naming the branch head.
  So board-side SEEN and READY notes existed before the squash; their instants are not
  in this clone.
- **Absent (named, never filled)** — the claim instant, the SEEN and READY note texts,
  the builder branch head sha, any FIX note text, and any brief-404/mirror leg for this
  row. Each absence bounds a named claim; none is read as a measured zero. Every local
  `burst/t_261212*` ref in this worktree points at HEAD `a578f340` (measured 2026-12-12),
  and no ref names the subject row, so the builder head is gone, not merely stale.

## Evidence table — subject-row chain (all UTC, 2026-12-12, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_26121214004918acb2` filed (id-stamped) | 14:00:49Z | 0 (origin) | D: row id |
| E2 | Claim instant | absent | 14:00:49Z <= claim <= 14:25:12Z | D bound: filing <= claim <= squash |
| E3 | Landed squash `f7c85d5392c6d6ec4ca2c9d4a2dcf0842053762a`, `SL-F F-c13: one goal has one source, and every page reads it there (burst agent git20, row t_26121214004918acb2)`, author = committer = the lander bot identity (no seat name on the commit), parent `b5d8fbcea7eb47310a63c933f1418949e1fcfa4b` (git1 wave178 study), 1 file +11/-2; ancestor of HEAD | 14:25:12Z | 1463 s after E1 | G: `git show` / `git rev-parse` this session |
| E4 | SEEN + READY notes: SEEN existed and the READY named the branch head (gate legs) | absent | READY <= 14:25:12Z (before E3); READY >= 14:00:49Z (after E1) | G-code: `land_gate.py:110-159`; instant NIC |
| E5 | Builder branch head named by that READY | absent | not reachable in clone | G: `git log --all --grep` returns one commit; every local `burst/t_261212*` ref sits at HEAD |
| E6 | Payload tree at the squash: `3a6641e0d6d0abae67267a42ffe2cd278fd21492`, file `skills/superleader/references/memory-playbook.md`, blob `9ed158a146a4c7c1d488d6b7b1dba8e828b2f78d` | 14:25:12Z | content delta vs parent: rule 14 reworded (1 line), Quick checklist line reworded (1 line), 9 lines of STUDY note added | G: `git show --stat`, `git ls-tree` |
| E7 | Blob persistence: `9ed158a146a4c7c1d488d6b7b1dba8e828b2f78d` identical at E3 and at HEAD | same | 0 s; no later commit touched the payload | G: `git ls-tree` at `f7c85d5` and at HEAD |
| E8 | Board LANDED flip for the subject row (brief `done_at`) | 14:27:52Z | 160 s after E3; 1623 s after E1 | B: fill12 allocation (git20) |
| E9 | Leader probe freeze: OPEN=0 for git20 | 14:35:58Z | 486 s after E8; 646 s after E3; 2109 s after E1 | B: fill12 brief intent |
| E10 | This refill row `t_2612121436534127a1` filed (the seat's replacement work) | 14:36:53Z | 541 s after E8; 55 s after E9; 2164 s after E1 | D: row id |
| E11 | Repo freeze in this worktree: HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` = `origin/main`, 0 commits ahead / 0 behind | committer 2026-12-12T10:40:04-05:00 ( = 15:40:04Z) | wall clock 2026-12-12T16:28:49Z, 48 min 45 s after the HEAD committer | G: `git log -1` / `git rev-list --left-right` / `date -u` this session |

Legs recomputed with stdlib `datetime`, 2026-12-12:

- filed -> squash 1463 s = 24 min 23 s (E1 -> E3); squash -> board LANDED 160 s =
  2 min 40 s (E3 -> E8); filed -> board LANDED 1623 s = 27 min 03 s (E1 -> E8).
- LANDED -> probe 486 s = 8 min 06 s; LANDED -> this row's filing 541 s = 9 min 01 s;
  probe -> this row's filing 55 s.
- **READY -> LANDED is not a point value on this row**: E4 has no second, so the only
  honest statements are the derived bounds READY -> squash <= 1463 s and READY ->
  LANDED <= 1623 s, with READY -> LANDED > 0. No minutes figure is printed for it.
- Composition of the measurable land leg: the squash 14:25:12Z is the 4th of 14 git
  stamps inside a 52 s window, and the hub flip 14:27:52Z is the 4th of 13 relayed
  seconds inside a 44 s window; the whole wave's last squash (14:25:49Z) precedes the
  wave's first flip (14:27:44Z) by 115 s.

## Wave position — 14 enumerated git commits against 13 relayed hub flips

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier G replayed
2026-12-12 at HEAD `a578f340`; lags/gaps are derived (G+B). The chain is linear:
`git log 11e01dc7f2f4af3898da46eb2318734d987d1285..5dba3be` returns exactly 14 commits,
each parent the previous chain commit, and `5e60a9f`'s parent is `11e01dc`
(2026-12-12T14:15:57Z).

| Pos (of 14) | Seat | Git commit | Git committer (G) | Filed (D) | Hub `done_at` (B) | Payload (G) | Lag (s) |
|---|---|---|---|---|---|---|---|
| 1 | git40 | `5e60a9f` | 14:24:57Z | 2026-12-12T11:49:28Z | 14:27:44Z | `studies/git40-wave175-landing-1212.md` | 167 |
| 2 | git9 | `196ffa2` | 14:25:03Z | 2026-12-12T12:02:11Z | 14:27:46Z | `studies/git9-wave176-landing-1212.md` | 163 |
| 3 | git1 | `b5d8fbc` | 14:25:08Z | 2026-12-12T12:22:47Z | 14:27:49Z | `studies/git1-wave178-landing-1212.md` | 161 |
| 4 | **git20 (subject)** | **`f7c85d5`** | **14:25:12Z** | **14:00:49Z** | **14:27:52Z** | `skills/superleader/references/memory-playbook.md` | **160** |
| 5 | git48 | `d2e16cc` | 14:25:17Z | 2026-12-12T11:49:38Z | 14:27:54Z | `studies/git48-wave175-landing-1212.md` | 157 |
| 6 | git37 | `8874000` | 14:25:22Z | 2026-12-12T11:49:26Z | 14:27:57Z | `studies/git37-wave175-landing-1212.md` | 155 |
| 7 | git39 | `a02998f` | 14:25:25Z | 2026-12-12T12:02:14Z | 14:28:01Z | `studies/git39-wave176-landing-1212.md` | 156 |
| 8 | git31 | `ca90683` | 14:25:29Z | 2026-12-12T11:49:16Z | 14:28:04Z | `studies/git31-wave175-landing-1212.md` | 155 |
| 9 | git3 | `d889597` | 14:25:33Z | 2026-12-12T12:02:06Z | 14:28:07Z | `studies/git3-wave176-landing-1212.md` | 154 |
| 10 | git28 | `bca968f` | 14:25:37Z | 2026-12-12T11:38:12Z | unrelayed (NIC) | `studies/git28-wave174-landing-1212.md` | — |
| 11 | git36 | `048efa9` | 14:25:40Z | 2026-12-12T11:49:24Z | 14:28:13Z | `studies/git36-wave175-landing-1212.md` | 153 |
| 12 | git11 | `eb4a6fc` | 14:25:42Z | 2026-12-12T14:00:43Z | 14:28:18Z | `skills/superleader/references/verification-landing.md` | 156 |
| 13 | git1 | `8cce8dc` | 14:25:45Z | 2026-12-12T14:15:52Z | 14:28:25Z | `skills/superleader/references/loop.md` | 160 |
| 14 | git18 | `5dba3be` | 14:25:49Z | 2026-12-12T11:37:59Z | 14:28:28Z | `studies/git18-wave174-landing-1212.md` | 159 |

Git order and hub order are identical for all 13 relayed rows (G+B, 2026-12-12).
Lags run 153-167 s with median 157 s (13 values, derived G+B); the subject's 160 s ties
git1's second row (`8cce8dc`, also 160 s) as the joint 4th-largest value, 3 s above the
median and 7 s below the wave maximum (`5e60a9f`, 167 s). Git gaps across the 14-chain:
median 4 s, min 2 s, max 6 s (13 gaps). Hub gaps across the 13 relayed flips: median
3 s, min 2 s, max 7 s (12 gaps); the 6 s hub gap between git3 (14:28:07Z) and git36
(14:28:13Z) is the slot the unrelayed `bca968f` (git28) occupies in git order, and the
7 s gap between git11 (14:28:18Z) and git1 (14:28:25Z) is the wave's widest hub gap.
The brief says 14 rows landed and enumerates 13 of them; the 14th, `bca968f`, is in the
git chain and its hub second is not relayed, so its position and lag are NIC — the
honest form is "4th of 13 relayed hub seconds, 4th of 14 git commits", never "4th of
14" unqualified.

### Wave composition — 11 of 14 are audits of earlier landings

Classed by payload path from the git stats above (G, 2026-12-12):

- 11 of 14 land `studies/<seat>-wave<NNN>-landing-1212.md` — an audit of an earlier
  wave's landing (SL-GOAL fill16 / fill23 / fill8 / fill2 rows).
- 3 of 14 land `skills/superleader/references/` rewrites: the subject `f7c85d5`
  (memory-playbook.md, SL-F), `eb4a6fc` (verification-landing.md, SL-E, 36/26) and
  `8cce8dc` (loop.md, SL-C, 6/6).
- 13 distinct seats, git1 twice (rows `t_26121212224762bcfb` and
  `t_2612121415526e8a49`, both landing inside one wave).
- Wave build spans (G, row-id decoded filing): the three reference-rule rows filed
  14:00:43Z-14:15:52Z (git11, git20, git1); the 11 study rows filed 11:37:59Z-12:02:14Z
  and were squashed within 52 s of each other, i.e. the lander batched them.

The recursion is the finding: a wave whose majority rows are landing audits produces
this row, which is itself a landing audit, which a later wave's audit will key by its
own row id. Seat-keyed tallies would merge them; this audit keys by row id throughout.

## What the landed diff actually changed

The squash changes exactly one file, `skills/superleader/references/memory-playbook.md`,
11 insertions and 2 deletions (G, `git show --stat f7c85d5`):

1. **9 added lines** — an HTML comment block at the top of the file carrying the row's
   own FIRST-GO STUDY note (ASKS / BEST / DATA / PLAN / DONE-10/10), naming the subject
   row id, the planner intent, the pin test and the planned reword.
2. **Rule 14 reworded (1 line)** — from `14. When a tool shows a fact to a reader ->
   read that fact, a fact a reader sees such as a goal, from its one home source each
   time it is shown, including the goal's title and its rule lines from the board, and
   make every page read it there, so every page reads it there; never carry a copy in
   the displaying tool or in a tool's own code, since a copy written in a tool's code
   goes stale and shows two goals.` to `14. When a tool shows a fact to a reader ->
   read it from its one home source each time it is shown, including the goal's title
   and its rule lines from the board; never carry a copy in the displaying tool or in
   its own code.` The indented `Why:` line, the marker `<!-- exam-case: C13 -->` and
   the numbering of rules 1-14 are untouched.
3. **One Quick checklist line reworded (1 line)** — the matching `- [ ] ...?` line, now
   ending in `?`, mirroring the shortened rule.

No test file is touched. The C13 pin test `tests/audit/test_memory_playbook_c13.py`
(5 tests) already asserts exactly what this reword must keep: rules 1-14 in order, the
marker alone directly above rule 14, the indented Why line, the six pinned fragments
("tool shows a fact", "reader", "one home source", "each time it is shown", "never
carry a copy", "displaying tool"), a verb-led action, exactly one matching checklist
line ending in `?`, and the absence of exam or private identity in the rule. It passes
at HEAD (5 passed, measured 2026-12-12), so the reword kept every pinned clause while
deleting the doubled ending and the situation restated inside its own action.

Payload file history, measured 2026-12-12 (`git log -- skills/superleader/references/memory-playbook.md`):
23 commits total; 15 C13-titled (git4 9, git1 2, git3 2, git20 1 — this row —, git37 1)
spanning 2026-12-08 to 2026-12-12; 4 SL-F CHECK rows; 4 pre-C13 skill commits. The
same rule 14 has been reworded or re-pinned 15 times on one file, and the earliest
predecessor on this exact payload is `03c3e1340312` (git1, row `t_261212005258556aec`,
2026-12-12T01:40:16Z, +3/-3), audited at `studies/git1-double-landing-1212.md`.

## Findings

**F1 — The landing is clean inside the clone and the payload persists, but the grade
stops at PASS-ID.** `f7c85d5` is an ancestor of HEAD, names seat + row id in its
subject, its parent is the immediately preceding wave commit (`b5d8fbc`), its diff adds
only the allocated file, and its blob `9ed158a` is byte-identical at the commit and at
HEAD (E3, E6, E7). No wrong-sha or extra-file land hides in this row, and no later
commit rewrote or deleted the payload. But `git log --all --grep=t_26121214004918acb2`
returns exactly one commit, so there is no builder squash to diff against and
PASS-EQUIV (file/blob equivalence against the builder head) is not gradeable — the same
limit the same seat recorded at wave174, and unlike wave196 where the branch head
`222ec10` was reachable. Identity rests on the row id inside the subject and the
single-file diff, never on clock proximity.

**F2 — READY->LANDED has no computable second on this row, and the bound is stated
instead of a number.** The lander's commit committer time is git-measurable (E3), the
hub flip is brief-relayed (E8), and the gate proves a SEEN and a READY existed before
the squash (E4, G-code) — but no READY instant, no READY sha and no builder head are in
this clone (E4, E5), and every local `burst/t_261212*` ref sits at HEAD (G). The
honest statements are READY -> squash <= 1463 s and READY -> LANDED <= 1623 s. Any
sentence of the form "git20 landed after an N-minute READY wait" would invent a READY
second; this study writes none. The measurable land leg it does have — squash 14:25:12Z
-> flip 14:27:52Z = 160 s — is 2 min 40 s, and the wave's median lag is 157 s over 13
relayed rows, so this row is not an outlier in its own wave.

**F3 — First-try-in-evidence, not first-try-proven.** Exactly one commit in the whole
clone names the row, it is one commit over the wave's base with no follow-up squash,
and the brief names no FIX round for it. A board-side FIX between the READY and the
squash is not excludable from this clone, so the verdict is "no FIX relayed and one
squash", not "no FIX". The brief-404 / mirror-lag question has the same grade: no such
leg is relayed for this row, so the lag is unmeasurable, never zero — the brief's
mirror-404 note (18 rows) and claimed-stuck note (17 rows) cover other seats' rows and
prove nothing here.

**F4 — The landed change is reword #15 of a rule a 5-test pin already covers, and the
row's own FIRST-GO note is the cargo.** The diff adds a STUDY comment, shortens rule 14
by deleting its own situation restatement and its doubled ending, and mirrors it in one
checklist line (E6). It adds no test and changes nothing the C13 pin can distinguish:
the pin's six fragments, its verb-led action, its marker placement and its "exactly one
matching checklist line" assertion all hold before and after. With 15 C13-titled
commits on this one file across five seats since 2026-12-08 (G), the fleet is paying a
full row cycle to reword an already-pinned rule. The one thing the payload does prove
is that the answer was written down before the first edit: the row's landed STUDY note
carries the reword's exact target sentence in its PLAN line, so FIRST-GO was honoured
where it is checkable. Graded as documentation upkeep, not behavioral gain.

**F5 — The FIRST-GO artifact survived where it normally does not.** The kit's
FIRST-GO rule puts the STUDY note on the board row; `tools/test_study_door.py`, the
check the preamble names, is not in this checkout (`tools/` holds only
`study_freshness_check.py`, measured 2026-12-12), and no board artifact is in the clone
(`.gitignore:7-8`). For the wave174 subject the note was hub-side only and is gone; for
this row the builder put the same note inside the landed payload as an HTML comment, so
it is git-reachable at HEAD and this audit can quote its ASKS/BEST/DATA/PLAN/DONE lines
as primary evidence (E6, E7). That is the one artifact the clone would otherwise have
lost, and it survived by accident of file choice, not by rule.

**F6 — Honest negatives.** (a) The claim instant, SEEN/READY note texts, the READY
sha, any FIX text and any mirror leg are absent (E2, E4, E5); each bounds a named claim
and none is read as zero. (b) The probe is brief-relayed; no board clock is recomputed
anywhere in this file. (c) 13 of 14 hub seconds are relayed, so the unrelayed
`bca968f` row's lag, rank and gap are stated as NIC, never borrowed from the git clock.
(d) The one READY row still awaiting verdict (git30, brief-relayed) is relayed without
a row id or sha, so it cannot be identified in this clone and no claim is made about it.
(e) The frozen cohort context — 18 mirror-404 + 17 claimed-stuck, 7 HELP7-released todo
unclaimed, git15 fill2 claimed+expired, scoped landed >=848 — is brief-relayed only and
is quoted as cohort context, not as this row's chain.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill12 brief (row `t_2612121436534127a1`): wave window 14:27:44Z-14:28:28Z, 14 rows, 12 seats zeroed, 13 relayed `done_at` incl. subject 14:27:52Z, probe 14:35:58Z OPEN=0, scoped landed >=848, other-open-rows context | 2026-12-12 | tool (60d) | E8, E9; F2, F3, F6 |
| S2 | squash `f7c85d5392c6d6ec4ca2c9d4a2dcf0842053762a` `git show` / `git log` / `git rev-parse` / `git ls-tree` re-measured in this worktree at HEAD `a578f340` | 2026-12-12 | tool (60d) | E3, E6, E7, E11; F1, F4 |
| S3 | the 14-commit wave chain `11e01dc..5dba3be` replayed with `git log`, plus every local `burst/t_261212*` ref | 2026-12-12 | tool (60d) | the wave table; F1, F5 |
| S4 | `skills/superleader/references/memory-playbook.md` history (`git log -- <path>`: 23 commits, 15 C13-titled, 4 SL-F CHECK) and the payload at `b5d8fbc`, `f7c85d5`, HEAD | 2026-12-12 | tool (60d) | E6, E7; F4, F5 |
| S5 | pin test `tests/audit/test_memory_playbook_c13.py` (5 tests, green at HEAD; pins marker, order, fragments, verb-led action, one checklist line) | 2026-12-12 (in tree) | tool (60d) | F4 |
| S6 | `studies/git7-wave196-landing-1212.md` (same-family audit one wave later: labelled clocks, tree-not-sha equivalence, the relayed READY second, point-value READY->LANDED 434 s) | 2026-12-12 | tool (60d) | F2; the BEST line |
| S7 | `studies/git20-wave174-landing-1212.md` (same seat, same wave-family shape: tier discipline, PASS-ID vs PASS-EQUIV, the unrelayed hub slot, wave enumeration, prior median lag 150 s) | 2026-12-12 | tool (60d) | evidence-boundary form; F1, F2; the wave table |
| S8 | `studies/git1-double-landing-1212.md` (git committer clock kept apart from board `done_at`; the earlier C13 landing `03c3e1340312` on this same payload file) | 2026-12-12 | tool (60d) | clock labelling; F4 |
| S9 | `superleader/land_gate.py:43-159` (`decide()`: SEEN before READY, no FIX after, READY names the branch head; `_is_ready`/`_is_seen`/`_is_fix` forms) | 2026-12-09 | tool (60d) | E4 existence bound; F3, F5 |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id filing decode YYMMDDHHMMSS UTC, validated 2026-12-10) | 2026-12-10 | tool (60d) | E1, E10; the Filed column |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S10) | 2026-12-10 | tool (60d) | sources classing; CHECK |

In-threshold dated sources: S1-S11 = 11 (>= 5 required), all dated inside the 60-day
tool threshold at the 2026-12-12 reference (the arithmetic below is proven math and is
not counted).

## Proven math (any age, not counted above)

- Arithmetic (stdlib `datetime`, 2026-12-12): 14:00:49 -> 14:25:12 = 1463 s;
  14:25:12 -> 14:27:52 = 160 s; 14:00:49 -> 14:27:52 = 1623 s; 14:27:52 -> 14:35:58
  = 486 s; 14:27:52 -> 14:36:53 = 541 s; 14:35:58 -> 14:36:53 = 55 s; 14:25:49 ->
  14:27:44 = 115 s; 14:28:18 -> 14:28:25 = 7 s.
- Wave lags: {167, 163, 161, 160, 157, 155, 156, 155, 154, 153, 156, 160, 159}, median
  157 s, min 153 s, max 167 s (13 relayed rows).
- Wave git gaps (13): median 4 s, min 2 s, max 6 s. Wave hub gaps (12): median 3 s,
  min 2 s, max 7 s.
- Shares: 160/1623 = 9.9% of the filed->LANDED span is the land leg; 1463/1623 = 90.1%
  is the build leg. This row spent 9x longer before its squash than between its squash
  and its board flip.
- Rule of three: one landing (n=1) supports no rate claim. The 160 s and the wave
  median are observations on this wave, corroborated in method (not in value) by S6-S8.

## Ranked conclusion (first = do first)

Weights: measurability 0.40, value per cost 0.30, reuse 0.30. Scores 1-5, justified by
F1-F6.

1. **R1 — Put the FIRST-GO STUDY note inside the deliverable, not only on the board.**
   Evidence: for the wave174 subject the note was hub-side only and is gone; for this
   row the builder embedded the same note in the landed payload as an HTML comment and
   it is readable at HEAD (F5), while the check the preamble names,
   `tools/test_study_door.py`, is absent from this checkout and `.superleader/` is
   gitignored (`tools/` holds only `study_freshness_check.py`, measured 2026-12-12).
   Action: make the note a required part of the diff for any row whose deliverable is
   a file — one comment block, the row id, ASKS/BEST/DATA/PLAN/DONE. Costs nothing,
   survives the branch, and turns a note the clone cannot see into primary evidence.
   (5 / 5 / 5 -> 5.00)
2. **R2 — Stop filing reword rows for a rule a pin test already covers, and grade the
   ones already filed as doc upkeep.** Evidence: 15 C13-titled commits on one file
   across five seats since 2026-12-08, the reword's target sentence written into the
   row's own STUDY note before its first edit, and the 5-test pin passing unchanged
   before and after (F4). Action: when a rule's pin covers its clauses, route the next
   effort to a check that can fail on a wrong rule or to a genuinely new behavior, and
   print such rows as documentation upkeep rather than gain. (4 / 5 / 4 -> 4.30)
3. **R3 — Stamp the builder head sha and the READY second on the LANDED note so
   READY->LANDED stops being uncomputable.** Evidence: this row's READY instant, READY
   sha and builder head are all absent (F2), so only a <= 1623 s bound can be printed,
   while wave196 got a point value (434 s) because its brief relayed the READY second.
   Action: relay READY at/by/sha on every fill row (the wave196 rank-2 repeat) and keep
   the builder branch reachable until the flip, so the grade can reach PASS-EQUIV.
   (5 / 4 / 3 -> 4.00)
4. **R4 — Enumerate a wave's hub seconds before ranking inside it, and never print an
   unrelayed slot as ranked.** Evidence: 13 of 14 hub seconds are relayed here; the
   14th (`bca968f`, git28) is in the git chain and its flip sits in the 6 s hub gap
   between git3 and git36, so its lag and rank are NIC (F6c). Action: write "4th of 13
   relayed / 4th of 14 git commits" as the default form for every wave study. (4 / 3 /
   4 -> 3.70)
5. R5 — **Refuted: "the READY->LANDED gap here is about 2 minutes" and "the row landed
   first-try".** The 160 s is squash->flip, not READY->flip (F2); and "no FIX relayed"
   is a bounded negative, not a first-try proof (F3). A report that prints either
   unqualified is wrong on this row.

## FILES

- `studies/git20-wave191-landing-1212.md` (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit, present before this
  row's first edit and left uncommitted per landed precedent
  `studies/git20-wave174-landing-1212.md` and `studies/git1-double-landing-1212.md`.

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave191-landing-1212.md`
  -> `60` (exit 0; >= 5 required). Re-measured after this line's own dates were added,
  so the count is stable for this file state.
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave191-landing-1212.md`
  -> `dated=13 oldest=2026-12-09 reference=2026-12-12`, exit 0 (no STALE line; 13 date
  tokens over the 12 source lines S1-S11 plus the in-body reference line, all inside
  the 60-day tool threshold).
- Pin test: `python3 -m pytest -q tests/audit/test_memory_playbook_c13.py`
  -> `5 passed` (measured this session).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 69.09s`
  (exit 0; checker sub-agent, final re-run this session, last line quoted verbatim).
- `git status --porcelain`: ` M opencode.json` (pre-existing harness edit, not this
  row's work) and `?? studies/git20-wave191-landing-1212.md` (this row's only added
  file).

## READY

READY burst/t_2612121436534127a1 (branch `burst/t_2612121436534127a1`; the head sha is
the tip commit that adds only `studies/git20-wave191-landing-1212.md`; CHECK output is
recorded above and repeated on the row note).