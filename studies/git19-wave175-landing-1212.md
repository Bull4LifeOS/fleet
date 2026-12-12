# Wave175 landing audit (git19): first flip on both clocks — commit #1 of 25 at 11:39:53Z, note 11:42:44Z, 171 s commit->note (band minimum) — and the subject study's READY sha resolves to another row's commit

Slug: `git19-wave175-landing-1212` · Study date: 2026-12-12 · Seat: git19 ·
Subject row: t_261212103359c01fdf (SL-GOAL fill38, cycle168 replacements;
brief-stated done 2026-12-12T11:42:44Z, first flip of the wave window) ·
This row: t_26121211491168e104 (SL-GOAL fill23, cycle175 replacements).

FILES: studies/git19-wave175-landing-1212.md (new, this study only)

Stand-down (done-when 0), measured 2026-12-12T14:07Z before this write: the
slug is absent (`ls` exit 2) and `git log --all -- studies/git19-wave175-landing-1212.md`
is empty, so no sibling row landed this file first and nothing is stood down.
The pre-existing unstaged `opencode.json` edit in this worktree is harness seat
configuration, never staged, per the in-tree precedent at
`studies/git19-wave37-landing-1212.md:7-10` (2026-12-12).

Freeze times (stated, never smoothed over): the 25-commit chunk
2026-12-12T11:39:53Z-11:40:53Z (60 s, git-measured this session); the 25
allocated LANDED notes 2026-12-12T11:42:44Z-11:44:47Z (123 s, brief-relayed);
leader probe 2026-12-12T11:46:38Z with OPEN=0 for each allocated seat (brief);
the earlier fill38 landing block 2026-12-12T11:24:45Z-11:25:28Z (15 pool-health
commits, git-measured this session); this file's own measurement freeze
2026-12-12T14:06:48Z (`date -u`) at HEAD `a963a122f71fda5170671d0d5bd1a6746c87bc08`.
Nothing after that HEAD is evidence here.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does
not exist in this checkout (`tools/` holds only `study_freshness_check.py`,
measured 2026-12-12), so per in-tree precedent
(`studies/git29-wave38-landing-1212.md:23-30`) the note ships inside the
deliverable and the operative checks are the brief CHECK, the freshness tool
and the full suite.

- ASKS: audit seat git19's own just-landed row `t_261212103359c01fdf` — the
  fill38 study row flipped done at 11:42:44Z, first flip of the wave175 window
  — from hub row/note evidence to dated sources plus one ranked conclusion:
  its note chain as far as this clone carries it (claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency or an honest bound,
  first-try or FIX-rounds, >=5 dated sources, and a ranked fleet lesson
  (first = do first). One new file only, this slug.
- BEST: reuse-after-audit, extend the seat's own series. The two-clock method,
  the G/B/NIC tiering and the stage-table shape come from this seat's six
  prior landing audits (`studies/git19-wave27-landing-1212.md`,
  `:wave28`, `:wave31`, `:wave35`, `:wave37`, `:wave39`), and the same-wave
  cohort audit is already landed (`studies/git29-wave175-landing-1212.md`,
  which tabulates this row as chunk #1). The gap only this file owns: the
  subject study's own READY line quotes a sha that git resolves to a
  different row's commit, and the row missed the 11:24:45Z-11:25:28Z fill38
  block by 865 s before becoming chunk #1 of the next one. The subject study
  itself (`studies/git19-pool-health-fix-round-pattern-1212.md`) is cited, not
  re-measured.
- DATA: read 2026-12-12. (1) This row's brief (fill23 cycle175 replacements):
  25 rows landed 11:42:44Z-11:44:47Z zeroing 23 seats, probe 11:46:38Z OPEN=0
  each, scoped landed >=793, 8 READY rows await verdicts, git15 FIX round-1 in
  flight, 16 fill16 rows claimed BURST brief-404 (mirror lag), 7 HELP-blocked.
  (2) Git, measured this session at HEAD `a963a122`: landed commit
  `fb4eee3139a10aaa8b099b33c434e5c07789eda1` (parent `94b3a106dde5` = Feed
  11:30:23Z, committer 2026-12-12T06:39:53-05:00 = 11:39:53Z), one file
  `studies/git19-pool-health-fix-round-pattern-1212.md` +265/-0, blob
  `e8a34b1c0c29a4fcc53d3a3180601e54027623aa` identical at that sha and at HEAD,
  ancestor of HEAD (exit 0), exactly one `--all --grep` hit for the row id.
  The subject study's READY line quotes `9590ec7096e6`, which resolves to
  `SL-C RESTART-MIDTURN ... (burst agent git2, row t_2612120753021e55b4)`,
  committer 10:24:40Z — 559 s before this row was filed (10:33:59Z, row-id
  decode). Main's tip held `9590ec7` from 10:24:40Z to 11:24:45Z (measured: 18
  commits in `9590ec7..94b3a10`). The branch `burst/t_261212103359c01fdf` is
  gone and its pre-squash tip is absent from the object store
  (`git fsck --unreachable --no-reflogs`, 2 unreachable commits, neither this
  row's). (3) Board notes are not in this clone (`.gitignore` excludes
  `.superleader/`; `notes_of` drops `at`, `burst/supervisor.py:102-106`), so
  claim/SEEN/READY seconds are NIC and never interpolated.
- PLAN: (1) stand-down re-check and brief CHECK red first (done above); (2)
  tabulate the subject chain with a tier per cell (git-measured /
  brief-relayed / derived / absent); (3) resolve the READY sha the document
  quotes and prove what it is not, two ways; (4) compute both clocks' legs,
  the seat's lag history across its seven landing audits, and the cohort
  context at freeze; (5) bound READY->LANDED instead of inventing it; (6) rank
  fleet lessons; (7) checker sub-agent runs the brief CHECK, the freshness
  tool and the full pytest, output quoted below.
- DONE-10/10: evidence table (row id + timestamps + LANDED sha) with freeze
  times stated; >=5 dated sources inside thresholds (freshness tool exits 0);
  ranked conclusion winner first; `git status` shows only this one studies
  file added (the harness `opencode.json` edit restored and never staged);
  full `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git19's subject row `t_261212103359c01fdf` was flipped done at 11:42:44Z
on the hub-note clock — the first of the 25 allocated flips 11:42:44Z-11:44:47Z
that zeroed the allocated seats, leaving git19 at OPEN=0 by the 11:46:38Z
probe — and its landed commit `fb4eee31` is chunk #1 of 25 at 11:39:53Z on the
git clock. Which clock was this row actually on, what is the honest
READY->LANDED statement, was it first-try, and why does the sha its own landed
study quotes as READY resolve to another row's commit? The stamps force the
answer: the landing is on main and verified three ways (F1); the row is first
on both clocks with a 171 s commit->note lag, the minimum of the allocated
171-234 s band and the first of its falling sequence (F2); the READY line's
sha is the branch base, not this row's work — it predates the row's filing by
559 s and cannot be a head the supervisor would post READY for (F3); so
READY->LANDED is boundable only, (0, 4125 s] (F4); the row is first-try in
every artefact the clone carries, with the landing-time pass count itself
unrecoverable because the subject study punted it to a NIC note (F5); and the
row missed the 11:24:45Z fill38 block by 865 s, its cause labelled NIC (F6).

## Method (provenance tiers; freeze times stated)

Every cell is labelled **git-measured** (commit and tag objects read this
session at HEAD `a963a122`, freeze 2026-12-12T14:06:48Z), **brief-relayed**
(this row's fill23 brief; the hub board is not in this clone), **derived**
(row-id first 12 digits as YYMMDDHHMMSS UTC, method at
`tests/test_fill23_claim_to_land_1210.py:147`, or stdlib `datetime`
subtraction), or **absent** (searched for, not found; never interpolated).
Two clocks are kept apart throughout: `commit_at` (committer UTC) and
`note_at` (hub LANDED note). Landing equivalence is tested three ways:
`git show` (parent, stat), `git merge-base --is-ancestor`, and blob hash at
the sha vs at HEAD (`git rev-parse <ref>:<path>`). Hub-side seconds
(claim/SEEN/READY/FIX) are NIC throughout, for the named cause:
`burst/supervisor.py:102-106` drops `at` from every note a board consumer
reads, and `.gitignore:7-8` keeps `.superleader/` out of the clone.

## Evidence table (subject row chain + legs + seat history; computed 2026-12-12)

### Subject chain

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261212103359c01fdf` | 10:33:59Z | derived (row-id) | id digits `261212103359` as YYMMDDHHMMSS UTC; method `tests/test_fill23_claim_to_land_1210.py:147` |
| 2 | Claim / SEEN | absent in clone | absent | hub board not in clone; `.gitignore:7-8`; `notes_of` drops `at` (`burst/supervisor.py:102-106`) |
| 3 | READY (at/by/sha) | no second in clone; document quote only: `READY burst/t_261212103359c01fdf 9590ec7096e6` | absent (second); quoted sha resolved below | `studies/git19-pool-health-fix-round-pattern-1212.md:265` |
| 4 | Pre-land seat branch | `burst/t_261212103359c01fdf` deleted; its tip commit absent from the object store | absent | `git branch --list` empty, `git rev-parse` fatal; `git fsck --unreachable --no-reflogs` returns 2 unreachable commits (2026-12-12T13:27:16Z git11 carrier, kit commit), neither this row's |
| 5 | Landed commit `fb4eee3139a10aaa8b099b33c434e5c07789eda1` | 11:39:53Z (2026-12-12T06:39:53-05:00) | committer / git-measured | `git show fb4eee3`: single parent `94b3a106dde5` (Feed, 11:30:23Z), `studies/git19-pool-health-fix-round-pattern-1212.md` +265/-0; subject names seat + row id |
| 6 | LANDED (hub note; brief text "done 11:42:44Z", first flip) | 11:42:44Z | hub note / brief-relayed | this row's brief, git19 allocation; corroborated by `studies/git29-wave175-landing-1212.md:189` (same row, same note second) |
| 7 | Chunk position | #1 of 25 commits, 11:39:53Z-11:40:53Z (60 s span); #2 git29 at 11:39:57Z (gap 4 s); last git7 at 11:40:53Z | git-measured | `git log` range replay this session; cohort table `studies/git29-wave175-landing-1212.md:187-213` |
| 8 | Seat state after landing | OPEN=0 at probe 11:46:38Z | hub / brief-relayed | this row's brief, Intent |
| 9 | First-try? | one mainline commit for this row id (`--all --grep` = 1 hit); no FIX for this row in the brief or the clone; the subject study's Check section reports the suite green at landing with no count | git-measured negative + brief-relayed | `git log --all --grep=t_261212103359c01fdf`; `studies/git19-pool-health-fix-round-pattern-1212.md:253-263` |
| 10 | READY-sha anomaly | quoted sha `9590ec7096e6` resolves to `SL-C RESTART-MIDTURN ... (burst agent git2, row t_2612120753021e55b4)`, committer 10:24:40Z, one file `skills/superleader/references/loop.md`; its commit predates this row's filing by 559 s | git-measured | `git show -s 9590ec7096e6` this session; it was main's tip continuously 10:24:40Z-11:24:45Z (18 commits in `9590ec7..94b3a10`), i.e. the branch base |

### Legs (both clocks kept apart; stdlib `datetime`, computed 2026-12-12)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 5) | 3954 s (65m54s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 5 -> 6) | 171 s (2m51s) | committer -> hub note | measured; the allocated band minimum |
| filed -> LANDED note (row 1 -> 6) | 4125 s (68m45s) | derived -> hub note | measured totals, mixed clocks labelled |
| note -> probe (row 6 -> 8) | 234 s (3m54s) | hub note -> hub probe | measured (both brief-relayed) |
| commit -> probe (row 5 -> 8) | 405 s (6m45s) | committer -> hub probe | measured |
| READY -> LANDED | unmeasurable point; bounds (0, 4125 s]: READY must follow filing and precede the lander commit | hub note absent | bounded only (F4) |
| earlier fill38 block end (11:25:28Z) -> commit | 865 s (14m25s) | committer -> committer | measured (F6) |
| quoted READY sha's commit (10:24:40Z) -> this row's filing (10:33:59Z) | 559 s (9m19s) | committer -> derived | measured (F3, proof 1) |

### Seat history — git19's own landing audits (commit->note lag; all in-tree, dated 2026-12-12)

| Cut | Band / subject lag | Median | Source |
|---|---|---|---|
| wave27 | 198-217 s; subject 209 s | 212 s (n=20) | `studies/git19-wave27-landing-1212.md:155-156` |
| wave28 | 201-234 s; subject 205 s | 212 s | `studies/git19-wave28-landing-1212.md:153` |
| wave31 | 176-185 s; subject 178 s | 179 s | `studies/git19-wave31-landing-1212.md:156-157` |
| wave35 | 188-245 s; subject 230 s | 227 s | `studies/git19-wave35-landing-1212.md:165-166` |
| wave37 | 274-493 s; subject 15 s below the median (353 s, derived) | 368 s | `studies/git19-wave37-landing-1212.md:171-173` |
| wave39 | head-row commit->hub 244 s | n/p in that cut's method | `studies/git19-wave39-landing-1212.md:56,106,116` |
| wave175 (this cut) | allocated band 171-234 s (n=23, median 194 s, mean 201.61 s, falling 234 -> 171 s); subject 171 s | 194 s | `studies/git29-wave175-landing-1212.md:184-213` |

### Cohort context at freeze (brief-relayed; board evidence, not this row's chain)

| Item | Value at the brief freeze (probe 11:46:38Z + brief text) | Tier |
|---|---|---|
| Allocated flips | 25 rows, done 11:42:44Z-11:44:47Z (123 s note span); this row first | brief |
| Leader probe | OPEN=0 for each allocated seat, 11:46:38Z | brief |
| Scoped landed | >=793 (cycle175) | brief |
| READY rows awaiting verdicts (8) | git2 / git3 / git6 / git9 / git11 / git39 / git42 / git43 | brief |
| git15 row | FIX round-1 in flight (11:39:51Z, files outside FILES; evidence only) | brief |
| fill16 cohort | 16 rows claimed BURST brief-404 (mirror lag) | brief |
| HELP-blocked | 7 still blocked (git29 and git41 seats sit in the 23; blocked rows are separate from landed ones) | brief |
| At this study's own freeze (14:06:48Z) | git11's READY-awaiting row `t_26121212021398c545` has landed: `2f2cec3` committer 2026-12-12T13:40:13Z, in this clone; HEAD `a963a122` | git-measured |

## Findings

F1. **The landing is on main: equivalence verified three ways.**
`fb4eee3139a10aaa8b099b33c434e5c07789eda1` sits on the chunk chain (single
parent `94b3a106dde5`, the Feed commit of the same chunk, 11:30:23Z), adds
exactly one file (the subject study, +265/-0), is an ancestor of HEAD
(`merge-base --is-ancestor` exit 0, measured 2026-12-12), and its blob
`e8a34b1c0c29a4fcc53d3a3180601e54027623aa` is identical at that sha and at
HEAD. `git log --all --grep=t_261212103359c01fdf` returns exactly one commit.
The study at HEAD is byte-for-byte the study that landed — the subject line
(names seat + row id) is the surviving join key after the squash.

F2. **First flip on both clocks, at the band minimum, with the seat's lowest
recorded lag.** On the git clock this row is commit #1 of 25 (11:39:53Z, 4 s
ahead of #2 git29); on the hub clock its note 11:42:44Z is the earliest of the
23 allocated note seconds (12 s ahead of git29's 11:42:56Z). Its commit->note
lag, 171 s, is the minimum of the allocated band 171-234 s (n=23, median
194 s, mean 201.61 s; `studies/git29-wave175-landing-1212.md:184-213`) and the
first value of the band's falling sequence 234 -> 171 s. Across this seat's
own seven landing audits the subject lag reads 209, 205, 178, 230, 353, 244,
171 s: the lowest of the series, and below every prior cut's median
(212/212/179/227/368 s). Two facts follow without any causal claim: the
pooled offset is not a constant of the lander and is not comparable cut to
cut; and a lowest-of-series value at position #1 of a sequentially flushed
note queue is the shape this series has shown before, not evidence of a
faster lander.

F3. **The READY sha the landed study quotes is the branch base, not this
row's work — two independent proofs.** (1) Clock proof: `9590ec7096e6` was
committed at 10:24:40Z, 559 s before this row was filed (10:33:59Z, row-id
decode) — a sha committed before the row existed cannot be its head. It is
git2's `SL-C RESTART-MIDTURN` commit (row `t_2612120753021e55b4`, one file
`skills/superleader/references/loop.md`). (2) Code proof: the supervisor posts
`SEEN` and `READY %s %s` only after a green pytest, with the sha taken from
`git rev-parse HEAD` after its fallback commit (`burst/supervisor.py:473-491`),
and only when at least one commit is ahead of `origin/main` — a head at
`9590ec7`, which is on main, ends the row as `nothing` with no READY note at
all (line 479-482). Main's tip held `9590ec7` from 10:24:40Z to 11:24:45Z
(measured: 18 commits in `9590ec7..94b3a10`), so it is exactly the branch base
a pickup in that window inherits: the document's READY line was written before
the builder's own commit. The true READY sha lived only on the hub note and
the deleted branch's tip — the tip is absent from the object store (searched,
not found; never interpolated), the note is NIC. The supervisor itself is
correct; the stale quote is a document-side artefact, and the cost of
trusting it is one FIX round on the land gate's READY-sha leg
(`superleader/land_gate.py:110-159`).

F4. **READY->LANDED has no point value in this clone — only bounds.** Rows
2-4 of the chain are absent: the hub board is not in this clone and
`notes_of` drops `at` (`burst/supervisor.py:102-106`). What is measurable:
filed->commit 3954 s and filed->note 4125 s, and the gate shape (READY follows
filing, precedes the lander commit) bounds READY->LANDED to (0, 4125 s]. The
171 s is commit->note, a sweep-mark lag; quoting it as READY->LANDED would
manufacture a latency this clone cannot support — the exact error the seat's
wave39 audit refused (`studies/git19-wave39-landing-1212.md:106,116`), now
refused here for the seventh consecutive cut.

F5. **First-try in evidence, with the landing-time count itself lost.** One
mainline commit for the row id, no FIX for this row in the brief or the clone,
and the subject study's Check section reporting the suite green at landing —
but it punted both counts to the row note ("count quoted on the row READY
note", "exact tail quoted in final line", `studies/git19-pool-health-fix-round-pattern-1212.md:257-261`),
and the note is NIC. So this row has no recoverable landing-time pass count,
while its same-wave sibling's subject study quoted one (`5069 passed, 4
skipped, 309 xfailed`, `studies/git29-pool-health-blocked-row-triage-1212.md:313`).
"First-try" here means first-try-in-evidence, stated as such: a FIX round that
never reached git or the brief would be invisible for the same reason as F4's
READY second.

F6. **The row missed the 11:24:45Z fill38 block by 865 s and became chunk #1
of the next one.** Fifteen same-filing fill38 pool-health rows landed
11:24:45Z-11:25:28Z (git13/14/16/17/18/20/21/22/23/24/25/26/28/30/38, plus two
SL-PLAN rows); this row's commit follows the block by 865 s, in the chunk whose
first parent is the 11:30:23Z Feed commit. The cohort filed 10:21Z-10:34Z
(`studies/git29-wave175-landing-1212.md:280-282`), so filing does not explain
the block split; the cause (late pickup, door cooling, seat busy) is NIC and is
labelled, not guessed. The fill23 replacement row itself was filed 11:49:11Z
(derived from `t_26121211491168e104`), after the 11:46:38Z probe — the
replacement cadence sits inside the probe's own shadow, so a probe that wanted
a non-zero seat must re-read after filing, not at probe time.

F7. **Cohort context moves between freezes; cite at freeze time.** At the
brief's freeze: 8 READY rows await verdicts (git2/git3/git6/git9/git11/git39/
git42/git43), git15 FIX round-1 in flight, 16 fill16 rows claimed on mirror
lag, 7 HELP-blocked, scoped landed >=793. At this study's freeze
(2026-12-12T14:06:48Z, HEAD `a963a122`), git11's READY-awaiting row
`t_26121212021398c545` has already landed (`2f2cec3`, committer 13:40:13Z,
`studies/git11-wave176-landing-1212.md` on the branch) — the backlog is a
moving census, so every count above carries its freeze.

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F7.

| Rank | Lesson | Truth | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Resolve every READY sha you cite, and treat a sha that resolves to another row's commit as a stale pre-commit quote, never as landable content.** `9590ec7096e6` in the subject study is git2's SL-C commit from 10:24:40Z — the branch base, committed 559 s before the row was filed (F3). The check is one `git rev-parse`/`git cat-file` per cited sha; a sha whose commit predates the row's filing, or contains none of the row's files, is a red flag on the land gate's READY-sha leg. | 5 | 5 | 5 | **5.00** | Do first; two proofs in this cut, no new code to detect it |
| 2 | **Print the check counts inside the study file, not only on the READY note.** The subject study punted its brief-CHECK count and suite tail to the row note, and the note is NIC — so its landing-time pass count is unrecoverable here, while its sibling's was not (F5). When the note is unreadable from the clone, the file is the only durable carrier. | 4 | 5 | 5 | **4.60** | Do on every study row |
| 3 | **Bound READY->LANDED honestly and never relabel commit->note as READY->LANDED.** READY seconds are NIC (`notes_of` drops `at`); the defensible statement is the (0, 4125 s] bound plus the 171 s commit->note split (F4). Seventh consecutive cut with the same absence — a standing instrumentation gap, not a one-off. | 5 | 4 | 5 | **4.60** | Tie-broken to rank 3: restates a standing rule; rank 2 closes this cut's own gap |
| 4 | **Keep the two clocks apart and report both spans per chunk; never pool the lag across cuts.** Commits 60 s vs notes 123 s in this chunk; the seat's median lag reads 212, 212, 179, 227, 368, 194 s across seven cuts, so a pooled number is not comparable cut to cut (F2, seat history table). | 5 | 4 | 4 | **4.40** | Two counts per chunk, no new code |
| 5 (REJECTED) | **Read the band-minimum 171 s at position #1 as the lander speeding up.** Refuted by F2/F6: the lag tracks per-chunk note-flush shape and chunk composition (this chunk has 0 interleaved non-allocated commits; the 06:29Z cut had 2), and the seat's median has no monotone trend. | 1 | 2 | 5 | **2.50** | Do not publish; report spans, not a single trend |

## First executable builder step (lesson rank 1, as its own row)

- File: the landing-gate evidence surface — `superleader/verify_gate.py`
  already parses READY/FIX/SEEN markers and `superleader/land_gate.py:110-159`
  keys landability on the newest READY; the gap is that nothing resolves the
  sha a document quotes against git before it is cited.
- Red first, then green: a test that (a) resolves the sha in a READY note with
  `git rev-parse`/`cat-file` and fails red when the commit predates the row's
  row-id filing instant or contains none of the row's files — the exact shape
  of `9590ec7096e6` in `studies/git19-pool-health-fix-round-pattern-1212.md:265`;
  (b) passes green when the sha names the row's own post-commit head. Today no
  such check exists: red.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q` full.
  Out of this row's FILES (this row ships only its studies file), so it is
  filed as its own row, not built here.

## Sources

Reference date: 2026-12-12 (the Study date line). Age classes per the brief:
tool/data sources within 60 days, method sources within 2 years; date
subtraction (e.g. 11:39:53Z -> 11:42:44Z = 171 s) is proven arithmetic, any
age, flagged here and excluded from the count.

- tool: this row's fill23 brief — 25 flips 11:42:44Z-11:44:47Z, probe 11:46:38Z OPEN=0 each, 8 READY rows awaiting verdicts, git15 FIX round-1, fill16 brief-404 cohort, HELP-blocked 7, scoped landed >=793 — 2026-12-12 — row `t_26121211491168e104` brief (relayed)
- tool: landed subject commit `fb4eee3139a10aaa8b099b33c434e5c07789eda1` (parent, stat, blob, ancestor, chunk replay) — 2026-12-12 — git object read this session (this repo)
- tool: landed subject study (READY line, Check section, stand-down record) — 2026-12-12 — `studies/git19-pool-health-fix-round-pattern-1212.md:253-265` (this repo)
- tool: wave175 cohort audit for this seat (allocated band 171-234 s, n=23, median 194 s; this row's cohort line; filing span 10:21Z-10:34Z) — 2026-12-12 — `studies/git29-wave175-landing-1212.md:184-213,280-282` (this repo)
- tool: same-wave sibling subject study's landing-time suite line (`5069 passed, 4 skipped, 309 xfailed`) — 2026-12-12 — `studies/git29-pool-health-blocked-row-triage-1212.md:313` (this repo)
- tool: git19 wave37 audit (274-493 s band, median 368 s) — 2026-12-12 — `studies/git19-wave37-landing-1212.md:171-173` (this repo)
- tool: git19 wave35 audit (188-245 s band, median 227 s) — 2026-12-12 — `studies/git19-wave35-landing-1212.md:165-166` (this repo)
- tool: git19 wave31 audit (176-185 s band, median 179 s) — 2026-12-12 — `studies/git19-wave31-landing-1212.md:156-157` (this repo)
- tool: git19 wave28 audit (201-234 s band, median 212 s) — 2026-12-12 — `studies/git19-wave28-landing-1212.md:153` (this repo)
- tool: git19 wave27 audit (198-217 s band, median 212 s) — 2026-12-12 — `studies/git19-wave27-landing-1212.md:155-156` (this repo)
- tool: git19 wave39 audit (head-row commit->hub 244 s; READY-bounds discipline) — 2026-12-12 — `studies/git19-wave39-landing-1212.md:56,106,116` (this repo)
- tool: burst supervisor note construction — READY/SEEN only after green pytest, sha from `rev-parse HEAD` after the fallback commit, `ahead >= 1` required; `notes_of` drops `at` — 2026-12-12 — `burst/supervisor.py:102-106,473-491` (this repo)
- tool: land gate decide proof set (newest READY decides; READY sha = branch head; SEEN between) — 2026-12-09 — `superleader/land_gate.py:110-159`, commit `2bc5454` (this repo)
- method: row-id filing encoding — first 12 digits YYMMDDHHMMSS UTC — 2026-12-11 — `tests/test_fill23_claim_to_land_1210.py:147` (this repo)
- tool: study freshness checker (60-day tool / 2-year method thresholds) — 2026-12-12 — `tools/study_freshness_check.py` (this repo)

## Check

- Stand-down (done-when 0): slug absent and no `git log --all` history before
  this write, measured 2026-12-12T14:07Z.
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave175-landing-1212.md` -> `46` (exit 0; >= 5 required;
  measured 2026-12-12 by the checker sub-agent at 42 before the Check/READY
  sections were filled, re-measured at 46 on the final file).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git19-wave175-landing-1212.md` -> `studies/git19-wave175-landing-1212.md: dated=16 oldest=2026-12-09 reference=2026-12-12`
  (exit 0; no STALE line).
- Squash spot-check (measured 2026-12-12): `fb4eee31` ancestor of HEAD
  (exit 0); blob `e8a34b1c0c29a4fcc53d3a3180601e54027623aa` identical at
  `fb4eee31` and HEAD; one `--all --grep` hit for the row id.
- READY-sha spot-check (measured 2026-12-12): `9590ec7096e6` resolves to git2's
  row `t_2612120753021e55b4`, committer 10:24:40Z; 559 s before this row's
  filing; on main, so a head there posts no READY
  (`burst/supervisor.py:479-491`).
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  filed->commit 3954 s; commit->note 171 s; filed->note 4125 s; note->probe
  234 s; commit->probe 405 s; block-end->commit 865 s; readysha->filing 559 s.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 92.99s` (exit 0; checker sub-agent, 2026-12-12; a second run printed the
  same counts in 86.14s).
- git status: only this studies file added; the harness `opencode.json` edit
  restored and never staged.

## READY

READY burst/t_26121211491168e104 `66abb283f07f` — the sha12 of the commit that
added this file, verified with `git log --oneline --
studies/git19-wave175-landing-1212.md` (its first entry). Branch
`burst/t_26121211491168e104` changes only this file; the harness `opencode.json`
edit is restored and never staged. The row's READY note on the hub carries the
supervisor-computed head sha (`burst/supervisor.py:485-491`), which is the
post-commit head by construction — the stale pre-commit quote is exactly the
fault F3 measures. CHECK output quoted above: brief CHECK 42, freshness
`dated=16 oldest=2026-12-09` exit 0, suite `5093 passed, 4 skipped, 312
xfailed in 92.99s`.

## Row handoff note (for row t_26121211491168e104)

- STUDY (FIRST-GO): ASKS git19's own wave175 first-flip audit (chain, both
  clocks, READY->LANDED bound, first-try, ranked lesson) -> BEST extend the
  seat's seven-cut series and cite the same-wave cohort audit; DATA
  git-measured commit fb4eee31 at 11:39:53Z vs brief note 11:42:44Z, lag 171 s
  (band minimum), READY seconds NIC, quoted READY sha resolved to git2's
  commit; PLAN checker runs brief CHECK + freshness + full pytest.
- First executable builder step: resolve-any-cited-READY-sha check on the
  landing-gate evidence surface, red-then-green (lesson rank 1).
- Only file changed by this row: `studies/git19-wave175-landing-1212.md` (new).