# Wave-212 landing: git4's F-c13 row is the FIRST flip (2026-12-12T18:42:29Z) of an 8-commit / 8-flip wave — commit→flip 148 s is the band minimum by position (not speed), READY is hub-only (0/8 payloads machine-parseable), and the payload is the fifth rewording of one playbook rule line in 11h15m, the first whose board-goal clause matches the kit rule's own sentence

Study date: 2026-12-12 · Seat: git4 · Slug: `git4-wave212-landing-1212`
This study row: `t_261212184911832c22` (SL-GOAL fill7, cycle212 replacements) ·
Subject (just-landed) row: `t_261212174534a5c723` (SL-F F-c13 "one goal has one
source, and every page reads it there"; LANDED note 2026-12-12T18:42:29Z per this
row's fill7 brief — the first flip of the wave window 18:42:29Z-18:43:01Z) ·
Landed sha: `8b52837c9809f4d505f058c10291fd3fd8c20991` (git-measured,
`git rev-parse 8b52837`; the squash commit on `main`, an ancestor of HEAD — HEAD
was `6f0e39b2f01fd88e70151e5482db515a58e287a1` at this row's freeze).

FILES: studies/git4-wave212-landing-1212.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured 2026-12-12T21:12:51Z: `git status --porcelain` shows
` M opencode.json`, present before this row's first edit). It is not this row's
file, is excluded from the commit, and is never committed by this row. The
in-tree precedent is `studies/git4-wave208-landing-1212.md:10-13` (2026-12-12),
recorded by this seat's four previous cuts.

## Stand-down check (Done-when 0, measured 2026-12-12 this run)

`studies/git4-wave212-landing-1212.md` is absent from this worktree
(`ls studies/ | grep -c wave212` = 0 — no wave-212 study of any seat is present
here), absent from every commit (`git log --all -- studies/git4-wave212-landing-1212.md`
is empty) and from every local/remote ref this clone holds. No sibling row landed
this slug first, so this study proceeds. The fill7 brief allocates this slug to
seat git4 alone; the six sibling studies (git21/git26/git27/git28/git29/git30)
are separate slugs and separate files, and this file neither reads nor replaces
them.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file
is absent in this checkout (measured 2026-12-12T21:12:51Z: `ls tools/` holds
`study_freshness_check.py` only among study tools; the same absence is recorded
in-tree by the newest cut at `studies/git31-wave216-landing-1212.md:28-31`).
The note is therefore written in-file ahead of the body, the pattern this seat's
last four cuts followed (`studies/git4-wave208-landing-1212.md:24-73`).

- **ASKS:** One new file `studies/git4-wave212-landing-1212.md` answering one
  question: seat git4's just-landed row `t_261212174534a5c723` flipped done at
  2026-12-12T18:42:29Z, the first flip of an eight-row wave (commits
  18:40:01Z-18:40:28Z, flips 18:42:29Z-18:43:01Z) that zeroed seven seats
  (leader probe 18:46:45Z: OPEN=0 each). What is its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED sha/at) as far as in-repo evidence
  carries it, its READY->LANDED latency and first-try status, what its payload
  changed versus the four earlier landings of the same playbook line the same
  day, and what is the ranked fleet lesson (first = do first)? Done-when:
  evidence table with timestamps + LANDED sha, >=5 dated sources, ranked
  conclusion, only this file committed, CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC/Q), the
  two-clock pairing keyed by row id, and the lag decomposition frame come from
  the same seat's `studies/git4-wave208-landing-1212.md` (2026-12-12) and
  `studies/git4-wave186-landing-1212.md` (2026-12-12); the lander rule mirrored
  is `superleader/land_gate.py` (last touch 2026-12-09). The gaps only this file
  fills: (a) the subject is a **rule row** (SL-F), not a study, so its landed
  artefact is a reference file and its READY stanza is hub-only — no builder
  refs exist in this clone, so the wave-208 "READY as a point" method cannot be
  repeated and the honest measure is commit→flip; (b) the wave is **8 commits /
  8 flips with all 7 non-git2 flip seconds quoted** in the brief, a denser
  sample than wave-208's 6/3; (c) the payload rewords one playbook rule line
  for the **fifth** time in one day, and the in-tree pin test
  (`tests/audit/test_memory_playbook_c13.py`) does not pin the clause that
  drifted.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `6f0e39b2f01fd88e70151e5482db515a58e287a1` (origin/main), replay freeze
  2026-12-12T21:12:51Z. Subject squash `8b52837c9809f4d505f058c10291fd3fd8c20991`
  resolves, is an ancestor of HEAD, names seat git4 + the subject row id, parent
  `7727d41`, diff exactly `skills/superleader/references/memory-playbook.md`
  (1 file, 2 insertions, 2 deletions), and its blob for that file
  (`8049892aeb56ada9c17aa2a3a09bea8f2d0b7d1a`) equals HEAD's blob — the squash is
  also the last touch of that file at HEAD. The eight wave commits sit in one
  linear first-parent chain with a 14m35s commit gap before them (0 commits in
  18:25:26Z-18:40:00Z). The four earlier C13 rewordings of the same line
  (`daea005` 07:25:07Z, `4523746` 09:45:01Z, `05448d7` 11:40:46Z, `f7c85d5`
  14:25:12Z) resolve and are replayed. 0 of 147 remote refs and 0 unreachable
  commits mention the subject row id. Brief-stated (tier B): the eight-row flip
  window 18:42:29Z-18:43:01Z, the seven quoted `done_at` seconds, the 18:46:45Z
  zero-open probe (OPEN=0 each), the open>=50 / every-seat>=1 restore claim, the
  scoped-landed >=928 claim, and the other-open-rows context. No board database
  is in the clone (`.gitignore` excludes it), and the in-tree note reader drops
  the event time (`burst/supervisor.py:102-107`), so hub note seconds are absent
  unless a landed text carries them; they are labelled, never invented.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit
  (resolve, ancestor, subject, parent, diff, blob equality, last-touch) and its
  position against the sibling squashes; (3) scan the eight landed payloads for a
  machine-parseable `READY <branch> <sha>` stanza and test every in-tree full
  sha for resolution; (4) tabulate the eight commits against the seven quoted
  flips and compute lag/tail/dwell/flush with stdlib `datetime`; (5) replay the
  four earlier C13 rewordings and grade the line's drift against the kit C13
  sentence; (6) measure the seat's zero→recover cycle across the day's three
  landings; (7) score the fleet lesson with weights stated first; (8) hand
  CHECK, freshness and the full suite to the checker sub-agent; (9) commit only
  this file, in two commits: content+CHECK, then the READY line naming the
  content commit (the parent-of-head pattern `git4-wave208` Finding 2 measured).
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK
  (>= 5); freshness exit 0; evidence table carries the subject row id, a tier
  per timestamp and the LANDED sha `8b52837`; >=5 dated sources inside the
  60-day tool class; ranked conclusion first = do first with a named winner and
  a first executable step; `git status` shows only this studies file added by
  this row (harness `opencode.json` edit excluded, see Scope note); full suite
  green with its last line on the RESULT line.

## Question

The burst-lander flushed eight rows between 2026-12-12T18:40:01Z and 18:40:28Z
and flipped them between 18:42:29Z and 18:43:01Z. Seat git4's row
`t_261212174534a5c723` was 1st of 8 on both clocks, with a 148 s commit→flip
wait and no readable READY note. Its landed payload rewords one memory-playbook
rule line for the fifth time that day. What does that chain prove about latency,
first-try landing, READY hygiene and the fill cycle; what did this row fix
versus the four earlier rewordings; and what must a lead do about a rule pin
that cannot see the clause that drifts?

Deciding terms:

- **Per-row state.** The gate decides one row's note list: newest READY, SEEN
  before it, no FIX after it (`superleader/land_gate.py:64-70,110-159`). No code
  flips a second row id when one row lands.
- **Two clocks, never subtracted across.** Git committer times and hub
  `done_at` times are labelled separately; an interval is derived only when
  both ends are quoted for the same row, and a cross-clock interval is always
  marked derived (D).
- **commit→flip is not READY→LANDED.** With no hub READY second in the clone
  (`burst/supervisor.py:102-107` drops the event `at`) and no builder refs, the
  only honest landing wait is squash-committer to `done_at`. It is never
  relabelled READY→LANDED.
- **A bounded negative is not PASS.** "No FIX commit in clone" and "no builder
  ref" are clone-bounded facts; they support a first-try *consistency* remark,
  never a per-row first-try verdict.

## Freeze times (stated once)

Subject row filing decoded 2026-12-12T17:45:34Z (tier D, row-id digits); this
study row filing decoded 2026-12-12T18:49:11Z (tier D, row-id digits); the seven
sibling fill rows' filing instants are not all in this brief and are not
decoded here. Subject landed squash `8b52837` committer 2026-12-12T18:40:01Z
(tier M); hub LANDED flip 2026-12-12T18:42:29Z (tier B, first of the wave
window); wave commit window 2026-12-12T18:40:01Z-18:40:28Z, 8 commits, 27 s
(tier M); wave flip window 2026-12-12T18:42:29Z-18:43:01Z, 8 rows, 32 s (tier B
window; 7 seconds quoted); leader zero-open probe 2026-12-12T18:46:45Z, OPEN=0
for each of the seven seats (tier B); this replay freeze 2026-12-12T21:12:51Z at
HEAD `6f0e39b` (tier M). Seat git4's three landings of the day, for the fill
cycle: `22bc3734` flip 2026-12-12T17:43:28Z (tier Q, quoted from
`studies/git4-wave208-landing-1212.md`), `bff89f7` committer 2026-12-12T18:25:16Z
(tier M, git4's fill3 wave-208 study), subject `8b52837` committer 18:40:01Z
(tier M).

## Evidence boundary

- **M (measured in git/code this run, 2026-12-12):** every commit sha, subject,
  parent, committer time, diff, blob identity, ancestry, last-touch; the
  8-commit wave chain and the 14m35s commit gap before it; the 0/8
  machine-parseable-stanza scan; the resolution test of the one in-tree full sha
  (`e2dc755` -> UNRESOLVED); the four C13 rewording commits; the 5-passing run
  of `tests/audit/test_memory_playbook_c13.py`; the 0-of-147 remote refs and
  0 unreachable commits mentioning the row id; all lag/tail/flush arithmetic
  (`git log`, `git show`, `git cat-file`, `git rev-parse`, `git merge-base`,
  `git for-each-ref`, `git fsck --unreachable`, stdlib `python3`).
- **B (brief/hub-stated, 2026-12-12):** the eight-row flip window
  18:42:29Z-18:43:01Z; the seven quoted `done_at` seconds (git4 18:42:29Z,
  git29 18:42:33Z, git28 18:42:37Z, git27 18:42:42Z, git26 18:42:51Z, git30
  18:42:56Z, git21 18:43:01Z); the 18:46:45Z zero-open probe; the open>=50 /
  every-seat>=1 restore claim; the scoped-landed >=928 claim; the
  other-open-rows context. No board artefact in the clone carries them.
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10,
  `tests/test_fill23_claim_to_land_1210.py:143-150`); all intervals, sums and
  positions computed with stdlib `datetime` this session.
- **Q (quoted from an earlier in-tree study, not re-measured):** the wave-208
  zeroing flip 2026-12-12T17:43:28Z and the 17:45:09Z probe, quoted from
  `studies/git4-wave208-landing-1212.md` (its tier B).
- **NIC (not in clone):** the subject's claim/SEEN/READY note seconds and
  bylines; the hub READY `at` field; any FIX note after READY; any
  brief-404/mirror-lag artefact for this row; git2's flip second and board
  state; the C13 planner brief (`docs/next_rows/` holds only `README.md` at this
  freeze); the fill rows' filing instants other than this row's and the
  subject's. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212174534a5c723` decodes to 2026-12-12T17:45:34Z | 2026-12-12T17:45:34Z | D | The row was filed at that instant (encoding validated 2026-12-10) | When git4 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (gate form: M, `superleader/land_gate.py:74-75`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and a clone cannot replay |
| 3 | READY note (branch/sha) | not in clone; 0 of 147 remote refs and 0 unreachable commits name the row id; no stanza in the landed artefact | NIC (bounded negative: M, `git for-each-ref` + `git fsck --unreachable` this run) | The row's branch and READY sha are not recoverable here | Any READY->LANDED latency; relabelling 148 s as READY->LANDED would be an invention |
| 4 | Builder content + READY-line commits | not in clone (same bounded negative as leg 3) | NIC | The builder-side commit split the wave-208 study measured cannot be replayed here | The subject's READY sha, or whether a FIX round happened builder-side |
| 5 | Landed squash `8b52837c9809f4d505f058c10291fd3fd8c20991`, subject names git4 + `t_261212174534a5c723`, parent `7727d41`, 1 file changed (`skills/superleader/references/memory-playbook.md`, 2 insertions, 2 deletions), ancestor of HEAD, file blob `8049892a` == HEAD's blob, last touch of that file at HEAD | committer 2026-12-12T18:40:01Z | M | PASS-ID (row id in subject + ancestor) and PASS-EQUIV (file blob equality) both gradeable; the landed text is exactly what HEAD carries | Full-tree equivalence outside the one file; that the hub paired on anything but the row id in the commit subject |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T18:42:29Z (first of the wave window) | B | Wave position (table below); commit→flip = 148 s (derived M+B) | Git identity of the flip — pairing rests on the row id in the commit subject |
| 7 | No FIX after the newest READY (K05); first-try? | no FIX commit in clone; the row landed, and the gate holds on a FIX after READY (`superleader/land_gate.py:110-159`) | M (rule) / NIC (hub notes) | The landing is consistent with a first READY and no FIX after it | A per-row first-try verdict for the hub note chain; the bounded negative is never printed as PASS |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12 with
stdlib `datetime`):

- filing (D, 17:45:34Z) -> landed squash (M, 18:40:01Z) = 3267 s (54m27s);
- filed row id (D) -> hub flip (B, 18:42:29Z) = 3415 s (56m55s);
- landed squash (M) -> hub flip (B) = **148 s (2m28s)** — commit→flip;
- READY line (NIC) -> hub flip (B) = **not derivable** — reported, never
  invented;
- this study row's filing (D, 18:49:11Z) -> subject flip (B) = -402 s
  (replacement filed 6m42s after the flip); leader probe (B, 18:46:45Z) ->
  this study row's filing (D) = 146 s (2m26s).

The 148 s is a **commit→flip** measure: both ends are quoted for the same row
(squash committer M, `done_at` B). It is a lander-wait measure for one row, never
a per-row latency proof for any other row, and never relabelled READY→LANDED.

## Wave position — 8 commits against 8 flips (7 flip seconds quoted)

Tier B seconds are this row's fill7 brief allocation (2026-12-12); git columns
are tier M replayed this run at HEAD `6f0e39b`; lags/tails/flush are derived
(M+B). Pairs are matched by the row id inside each commit subject, never by time
proximity. The brief states 8 rows landed in the 18:42:29Z-18:43:01Z window and
quotes seven `done_at` seconds; git independently shows exactly 8 commits
between the 18:25 wave's last commit `7727d41` (18:25:25Z) and this freeze, in
one linear first-parent chain, with 0 commits in the 14m35s gap
18:25:26Z-18:40:00Z.

| Pos (commit) | Seat | Row id | Commit | Commit UTC (M) | Hub `done_at` (B) | Lag s |
|---|---|---|---|---|---|---|
| **1** | **git4 (subject)** | **`t_261212174534a5c723`** | **`8b52837`** | **18:40:01** | **18:42:29** | **148** |
| 2 | git29 | `t_261211022213ee3517` | `318098e` | 18:40:04 | 18:42:33 | 149 |
| 3 | git28 | `t_2612110222117166a9` | `6a6bcf5` | 18:40:08 | 18:42:37 | 149 |
| 4 | git27 | `t_261212170050cd2663` | `09fb0e6` | 18:40:11 | 18:42:42 | 151 |
| 5 | git2 | `t_2612121745323d9890` | `b517aa8` | 18:40:13 | not quoted (inside window) | n/a |
| 6 | git26 | `t_261212172211dbe073` | `705479b` | 18:40:17 | 18:42:51 | 154 |
| 7 | git30 | `t_26121217341700229f` | `c5256c1` | 18:40:22 | 18:42:56 | 154 |
| 8 | git21 | `t_261211022205d0d2a7` | `1e04f00` | 18:40:28 | 18:43:01 | 153 |

Wave statistics computed this run: commit span 27 s (8 commits, M); flip span
32 s (8 rows, B window); dwell (last commit -> first flip) 121 s (M+B); quoted
lag n = 7, min 148 s, max 154 s, band 6 s, mean 151.1 s, median 151 s. The
seven quoted pairs are monotonic in commit order (1st commit -> 18:42:29Z,
2nd -> 18:42:33Z, ... 8th -> 18:43:01Z), so order preservation holds for every
measurable pair; git2's flip falls inside the same 32 s window but its second is
not in the brief and is not invented here.

Each quoted lag decomposes as `tail wait + dwell + flush position`, where tail
wait is the last commit minus this commit, dwell is the first flip minus the last
commit, and flush position is this flip minus the first flip. Subject (git4):
27 s + 121 s + 0 s = 148 s; git29: 24+121+4 = 149 s; git28: 20+121+8 = 149 s;
git27: 17+121+13 = 151 s; git26: 11+121+22 = 154 s; git30: 6+121+27 = 154 s;
git21: 0+121+32 = 153 s. The subject has the **smallest** quoted lag while
carrying the **largest** tail wait (27 s, first commit) — its minimum comes from
flush position 0 (first flip), a position, not a lander-speed difference.

## READY hygiene across the eight landed payloads (measured 2026-12-12)

Payload classes: six SL-GOAL study files, two rule-reference files (git4's
F-c13, git2's E-c6). Machine-checkable means the exact stanza form
`READY <branch> <sha>` resolvable against this clone.

| Seat | Landed artefact | Exact-form stanza | Full sha in payload resolves? |
|---|---|---|---|
| git4 (subject) | `skills/superleader/references/memory-playbook.md` | none (rule file; hub note only) | n/a |
| git29 | `studies/ready-but-todo-anomaly-1210.md` | none (prose mentions only) | n/a |
| git28 | `studies/burst-census-instruments-1210.md` | none (prose mentions only) | n/a |
| git27 | `studies/git27-wave204-landing-1212.md:482` | none — prose line quoting content commit `e2dc7557` | **UNRESOLVED** at this HEAD |
| git2 | `skills/superleader/references/verification-landing.md` | none (rule file) | n/a |
| git26 | `studies/git26-wave206-landing-1212.md` | none (prose mentions only) | n/a |
| git30 | `studies/git30-wave207-landing-1212.md` | none (prose mentions only) | n/a |
| git21 | `studies/pulse-revert-outcomes-1210.md` | none (prose mentions only) | n/a |

0 of 8 payloads carry the exact form (wave-208 was 1 of 6, and that one was this
seat's own `git4-wave186` payload). So the wave's eight-for-eight landing is
evidence about the lander's throughput, **not** about READY hygiene: the scan
that would catch a drifted stanza does not exist in-clone for any of these rows,
and the one full sha any payload does quote does not resolve. This study's own
READY line (§READY) keeps the bare form with a resolving sha, continuing the
pattern `git4-wave208` first made clean.

## The C13 line: five landings of one rule line in 11h15m (measured 2026-12-12)

The subject's diff is two lines of `skills/superleader/references/memory-playbook.md`:
rule 14 under the `<!-- exam-case: C13 -->` marker and its matching
`## Quick checklist` audit line. Git history shows the same two lines were
reworded by five landed rows on 2026-12-12:

| # | Commit (M) | Committer UTC | Seat / row id | Rule 14's board-goal clause after the landing |
|---|---|---|---|---|
| 1 | `daea005` | 07:25:07 | git4 `t_261212065310f2b0f3` | absent — "read the fact from its one home source each time it is shown and never carry a copy in the displaying tool" |
| 2 | `4523746` | 09:45:01 | git4 `t_2612120753060129aa` | "including **a** goal's title and its rule lines **from the board**" |
| 3 | `05448d7` | 11:40:46 | git4 `t_261212095427687639` | bloated: "read **that fact, a fact a reader sees such as a goal**, ... and **make every page read it there, so every page reads it there**; ..." |
| 4 | `f7c85d5` | 14:25:12 | git20 `t_26121214004918acb2` | tightened: "including **the** goal's title and its rule lines **from the board**" |
| 5 | **`8b52837` (subject)** | **18:40:01** | **git4 `t_261212174534a5c723`** | **"including the board's own goal title and rule lines"** — matches the kit C13 rule's own sentence ("a page shows the board's own goal title and rules, never a copy written in a tool's code") |

Span 07:25:07Z-18:40:01Z = 11h14m54s; each landing also rewrote the checklist
line in lockstep (2 insertions, 2 deletions per commit). The in-tree pin
`tests/audit/test_memory_playbook_c13.py` passes at HEAD (5 passed, measured
2026-12-12 this run) because it pins **shape and keywords** — marker placement,
` -> ` split, the six keyword parts, one checklist line ending `?` — and never
the board-goal clause. All five rewordings kept every pinned part green, which
is exactly why the pin could not stop the churn.

## Findings

1. **The subject's 148 s is the band minimum by position, and two waves now
   agree.** Every quoted lag decomposes exactly as `tail + dwell + flush`; the
   dwell (121 s) is common to all eight rows; the subject is first commit and
   first flip, so its lag is the minimum even though its tail wait is the
   largest. Wave-208's subject was the *last* commit and the *last* flip and
   also held the minimum lag (0 tail). Per-row lag is wave composition, not
   per-row lander speed: do not tune a per-row latency target from one wave, in
   either direction.
2. **READY->LANDED is not measurable for this subject, and the clone says so
   three ways.** No remote ref (0 of 147) and no unreachable commit names the
   row id; the landed artefact is a rule file with no stanza; and 0 of 8 wave
   payloads carry the exact `READY <branch> <sha>` form, the one full sha quoted
   in-tree (`e2dc7557`, git27) being UNRESOLVED. The honest wait is
   commit→flip = 148 s. First-try is a bounded negative only: the row landed and
   no FIX commit is in the clone, which is consistency with a first READY, never
   a verdict.
3. **The build stage dwarfed the landing stage by 22x, and the seat reordered
   its own rows.** Filing (17:45:34Z) -> subject squash (18:40:01Z) is 3267 s;
   commit->flip is 148 s. The subject row was filed 2m26s *before* the seat's
   fill3 study row (`t_261212174800106a98`, filed 17:48:00Z, landed `bff89f7`
   18:25:16Z) yet landed 14m45s *after* it. A lead optimising the lander can
   reach at most 148 s of the 3415 s filing->flip span; the lever is
   dispatch/build latency (H01), not the drain.
4. **The zero->recover cycle is replacement-driven and fully measured for this
   seat.** Zeroed 17:43:28Z (Q, wave-208); the fill3 study row landed 18:25:16Z
   (M) and kept the seat building; the subject landed 18:42:29Z (B); the leader
   probe saw OPEN=0 at 18:46:45Z (B) — 63m17s after the wave-208 zeroing; this
   fill7 replacement row was filed 146 s after the probe (D). OPEN counts
   *unclaimed* rows: a seat mid-build on its claimed row also reads OPEN=0. The
   18:46:45Z probe caught seven seats in exactly that steady state — the normal
   posture of a one-row-per-fill pipeline between fill waves, which is what the
   fill7 wave (this row among them) exists to restore (open>=50, every-seat>=1,
   tier B).
5. **A rule line that drifts from its kit source is C13's own failure inside the
   playbook.** The kit rule says a page shows "the board's own goal title and
   rules" and its Why line names the failure: a copy kept in a tool's code
   drifts stale. The playbook line is the fleet's read-out of that rule; four
   rewordings carried the board-goal clause as "the goal's title and its rule
   lines from the board" (or nothing), and one bloated it. The subject's touch
   is the first whose clause matches the kit sentence. Five landings, 11h15m,
   one keyword-shape pin: that is the measured cost of a pin that cannot see the
   clause that drifts.
6. **Row-level and seat-level counting diverge again.** Eight rows landed; the
   brief allocates seven seats as zeroed; git2's row (5th commit) is not among
   the seven, so git2 held other open work at 18:46:45Z (tier B; git2's board
   state is NIC). Wave-208 was 6 rows / 3 seats zeroed. An audit keyed on seats
   cannot enumerate the wave's rows; an audit keyed on rows cannot say which
   seats emptied.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (1-5, 5 best): **C1** false-close avoided
(0.40) · **C2** source-drift stopped, churn ended (0.30) · **C3** per-row
latency and identity truth kept (0.20) · **C4** cost to run (0.10, 5 =
cheapest).

| Option | C1 0.40 | C2 0.30 | C3 0.20 | C4 0.10 | Weighted |
|---|---|---|---|---|---|
| A. Extend `tests/audit/test_memory_playbook_c13.py` with a board-goal clause assertion ("the board's own goal title" in rule 14 and its one checklist line) and keep the per-row wave audit cadence (winner) | 5 | 5 | 4 | 4 | **4.70** |
| B. Status quo: file a new SL-F rewording row whenever the line reads off | 1 | 1 | 3 | 5 | 1.80 |
| C. Freeze rule 14's bytes outright; no C13 row may touch the line without a kit-rule change | 3 | 4 | 2 | 4 | 3.20 |
| D. Read the zero-open seat probe as evidence of rule-line health | 1 | 1 | 1 | 5 | 1.40 |

Arithmetic: A = 2.00+1.50+0.80+0.40 = 4.70. B = 0.40+0.30+0.60+0.50 = 1.80.
C = 1.20+1.20+0.40+0.40 = 3.20. D = 0.40+0.30+0.20+0.50 = 1.40.

**Winner: Option A.** It stops the measured churn at its source (Finding 5)
without freezing wording a future kit-rule change would legitimately alter (C is
refuted by the subject itself: the line *needed* the 18:40:01Z touch to reach
the kit sentence, so a byte freeze before it would have pinned the drift). B is
refuted by five landings in 11h15m under a green pin. D is refuted because the
probe reads seats, not text (Finding 4). A keeps the honest latency/identity
measures of Findings 1-3 untouched. The same per-row audit cadence won
`git4-wave208`; this wave adds the missing clause pin to it.

## First executable step

Follow-up builder row, stdlib only, no change to this row: one new test in
`tests/audit/test_memory_playbook_c13.py` asserting that rule 14 and its single
matching `## Quick checklist` line carry the phrase "the board's own goal
title", red on the four predecessor rewordings (`daea005`, `4523746`, `05448d7`,
`f7c85d5` — none carries the phrase) and green on the subject's landed wording
in `8b52837`. Companion, same row: extend this file's own family check (proposed
in `studies/git4-wave208-landing-1212.md:279-290`) so a study payload's READY
stanza must be the exact form with a resolving sha — red on `git27-wave204:482`
(prose + unresolvable `e2dc7557`), green on this file's §READY line.

## Risks and open questions

- **Hub note times are not in the clone.** `burst/supervisor.py:102-107` drops
  the event `at`, so claim/SEEN/READY/FIX seconds are unreadable here; only the
  brief's quoted flips and the landed text are usable, and both are labelled.
- **READY->LANDED is reported as not derivable, not as 148 s.** Any later audit
  that quotes a READY second for this row from the board should replace leg 3
  of the evidence table; nothing in this file should be read as that second.
- **git2's flip second is unquoted.** The window bounds and the seven quoted
  pairs are used; git2's lag is not stated and no order inference is leaned on
  beyond the measurable pairs.
- **One seat's fill cycle.** The zero->recover numbers (Finding 4) are a single
  seat's single afternoon; the other six seats' filing instants are not in this
  brief and are not decoded here.
- **The C13 planner brief is absent at this freeze.** `docs/next_rows/` holds
  only `README.md`; the brief `studies/git4-wave208-landing-1212.md:323` cites
  for git34's C13 plan is NIC here, so the line's original intent is read from
  the kit rule and the test file's own STUDY docstring
  (`tests/audit/test_memory_playbook_c13.py:6-41`).
- **Ref reads are fetch-time.** No network calls were made; remote tips are
  whatever this clone held at the 21:12:51Z freeze.

## Sources

Reference date is the study date at the top. Tool sources within 60 days; method
sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, git objects measured this run (subject squash, parent, blob equality, last-touch, 8-commit wave, 14m35s gap, 0/8 stanza scan, ref/unreachable scans) | 2026-12-12 | `8b52837`, `7727d41`, `bff89f7`; HEAD `6f0e39b`; commands at freeze 21:12:51Z | tool (60d) | PASS-ID, PASS-EQUIV, wave table, READY-hygiene table |
| 2 | tool, subject's landed payload | 2026-12-12 | `skills/superleader/references/memory-playbook.md` (rule 14 + checklist line), blob `8049892a` | tool (60d) | The landed change; the C13 line table row 5 |
| 3 | tool, in-tree C13 pin | 2026-12-12 | `tests/audit/test_memory_playbook_c13.py:65-129` (5 passed measured this run; provenance row `t_2612101419281a7e48`) | tool (60d) | The toothless-shape finding; the extension point |
| 4 | tool, the four predecessor C13 rewordings | 2026-12-12 | `daea005` 07:25:07Z, `4523746` 09:45:01Z, `05448d7` 11:40:46Z, `f7c85d5` 14:25:12Z | tool (60d) | Churn measurement; red cases for the clause assertion |
| 5 | tool, same-seat predecessor study | 2026-12-12 | `studies/git4-wave208-landing-1212.md` (tier method; wave-208 zeroing Q; READY-as-point method; companion check proposal at :279-290) | tool (60d) | STUDY/tier frame; fill-cycle chain; the check this file extends |
| 6 | tool, land gate | 2026-12-09 | `superleader/land_gate.py:64-70,110-159` (last touch `2bc5454`, 2026-12-09) | tool (60d) | Per-row gate unit; SEEN-before-READY and no-FIX-after-READY legs |
| 7 | tool, board note reader | 2026-12-12 | `burst/supervisor.py:102-107` (last touch `d5cdeba`, 2026-12-12) | tool (60d) | Why hub note seconds are NIC |
| 8 | tool, freshness age classes | 2026-12-12 | `tools/study_freshness_check.py:30,73-77` | tool (60d) | This table's classes |
| 9 | tool, row-id filing decode validation | 2026-12-12 | `tests/test_fill23_claim_to_land_1210.py:143-150` (validation dated 2026-12-10 in its text) | tool (60d) | Filing instants (D tier) |
| 10 | tool, newest study cut, same door-absence record | 2026-12-12 | `studies/git31-wave216-landing-1212.md:28-31` | tool (60d) | FIRST-GO note placement when `tools/test_study_door.py` is absent |
| 11 | method, queueing identity (proven math, named any-age, kept out of the dated count) | no date (proven math) | `lag = tail wait + dwell + flush position` on one work-conserving drain | method, any age named | Why the 148-154 s band is composition, not per-row speed |

In-threshold dated sources: rows 1-10 (all 2026-12-09 to 2026-12-12, within 60
days); row 11 is kept out of the tool tally by its method class; the >=5 floor
is met by rows 1-10 alone.

## FILES

- studies/git4-wave212-landing-1212.md (new; this row's only file)

## CHECK

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave212-landing-1212.md`
-> `50` (floor >= 5; the count includes this section's own quoted freshness line).
Freshness: `python3 tools/study_freshness_check.py studies/git4-wave212-landing-1212.md`
-> `studies/git4-wave212-landing-1212.md: dated=15 oldest=2026-12-09 reference=2026-12-12`,
exit 0.
Scope: `git status --porcelain` before commit shows ` M opencode.json`
(pre-existing harness edit, excluded) and `?? studies/git4-wave212-landing-1212.md`;
this row commits only the studies file, in three commits (content; CHECK output
+ READY line; CHECK count corrected to the re-measured value).
Suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed` (exit 0;
checker sub-agent run on the final tree, 2026-12-12). The in-tree C13 pin
`tests/audit/test_memory_playbook_c13.py` -> `5 passed` (exit 0).

## READY

READY burst/t_261212184911832c22 698a673

(The sha names the commit carrying this study's CHECK output and measured
freeze; the final commit adds only this READY line, so the named sha is the
branch head's parent — the structural fact Finding 2 measures and this seat's
`git4-wave208` stanza first made clean. Branch equals `burst/<this row id>`
exactly, and the sha resolves once the final commit exists.)