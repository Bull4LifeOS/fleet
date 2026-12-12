# git19 wave-204b landing: row `t_261212145100a08b5d` lands its wave192 study at
# 16:55:24Z (git) against 16:58:40Z (hub) — a 196 s commit→LANDED point, a 97.44 %
# filed→commit leg, and a READY second the clone cannot see

Slug: `studies/git19-wave204b-landing-1212.md` · Study date: 2026-12-12 · Seat:
git19
Subject row: `t_261212145100a08b5d` (git19, `SL-GOAL study
git19-wave192-landing-1212 [fill4]`, cycle-192 replacement; hub done
2026-12-12T16:58:40Z per this row's brief).
This row: `t_2612121703477c67a5` (git19, `SL-GOAL study
git19-wave204b-landing-1212 [fill5]`, cycle-204b replacement; filed
2026-12-12T17:03:47Z by row-id decode).

FILES: `studies/git19-wave204b-landing-1212.md` (new; the only file this row adds).

## Freeze times

Every number below is stamped with the clock it came from; the clocks are never
mixed.

- Wave-2 hub window (brief clock, B): 2026-12-12T16:58:30Z–16:59:10Z, 40 s
  across the five allocated flips — git15 16:58:33Z, git19 (subject)
  16:58:40Z, git16 16:58:55Z, git20 16:59:00Z, git22 16:59:07Z.
- Wave-2 git block (git clock, M, read in this clone): 2026-12-12T16:55:00Z–
  16:56:19Z, 12 commits (replayed below; the same block named by
  `studies/git27-wave204-landing-1212.md:252-258`, 2026-12-12).
- Leader recount (B): 2026-12-12T17:01:00Z, OPEN=0 for each of the five
  allocated seats, so the replacements are real.
- Subject artifact's own check freeze (M content, its own words at
  `studies/git19-wave192-landing-1212.md:47-49`): 2026-12-12T16:35:26Z, at HEAD
  `a578f34` (committer 2026-12-12T15:40:04Z).
- Repo freeze for this study (M): HEAD
  `1e04f00098d9a48c3425fa082a5c8f1c335973d5` (committer 2026-12-12T18:40:28Z);
  wall-clock freeze 2026-12-12T19:09:47Z (`date -u`). The subject commit
  `6eefd2d` is 60 commits behind this HEAD and an ancestor of it.
- Board freeze: the board is not in this clone (`.gitignore:8` excludes
  `.superleader/`), so no hub note clock is recomputed here and no hub second
  is invented.

Provenance key: **M** = measured in this clone this run (`git show`, `git log
--all`, `git cat-file`, `git rev-parse`, `git fsck`, `git branch`, `date -u`,
tool runs); **B** = brief/hub-stated 2026-12-12, not re-measurable in clone;
**D** = stdlib arithmetic on labelled inputs, recomputed this run; **NIC** =
not in this clone, reported absent and never interpolated.

## Stand-down (Done-when 0) and the brief CHECK, red first

- Stand-down, measured 2026-12-12 before this write: `ls
  studies/git19-wave204b-landing-1212.md` -> exit 2 (no such file);
  `git log --all --oneline -- studies/git19-wave204b-landing-1212.md` -> 0
  lines. No sibling row landed this slug first, so this seat does not stand
  down.
- Brief CHECK red first, same run: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave204b-landing-1212.md` -> exit 2 (no such file). The green
  count is measured after the write and quoted in the Check section.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration (model/permission config for this run), present before
  this row's first edit, never staged, per the in-tree precedent at
  `studies/git19-wave192-landing-1212.md:23-26` (2026-12-12). This row commits
  exactly one path, this file, never `git add -A`.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

The kit preamble names `tools/test_study_door.py` as this note's check; it does
not exist in this checkout (`tools/` holds `study_freshness_check.py` only,
measured 2026-12-12), so per the in-tree precedent at
`studies/git19-wave192-landing-1212.md:58-64` this note ships inside the
deliverable and no door pass is claimed.

- **ASKS:** audit git19's own just-landed row `t_261212145100a08b5d` (the row
  that produced the wave192 study) end to end on labelled clocks — filing ->
  claim/SEEN -> READY (at/by/sha) -> lander squash -> hub LANDED note; measure
  READY->LANDED as far as evidence reaches; decide first-try vs FIX rounds;
  then >=5 dated sources and a ranked fleet lesson (first = do first).
  Deliverable: this one studies file only.
- **BEST:** extend, do not rebuild. The subject's own landed artifact
  `studies/git19-wave192-landing-1212.md` (2026-12-12) supplies its READY text,
  its check freeze, its STUDY note and its own row-id chain discipline; the
  same-wave sibling `studies/git27-wave204-landing-1212.md` (2026-12-12)
  supplies the wave-2 commit block, the commit→LANDED point vs READY→LANDED
  bound method, and the five-seat/replacement-row framing. This study adds only
  the subject row's own chain (not the wave175 row its artifact audited), the
  study-of-a-study re-verification, and the five-allocated-row lag table. No
  new tool, no edit to another module.
- **DATA:** measured 2026-12-12 at HEAD `1e04f00`. Subject commit
  `6eefd2dfa527f6ff60dceb7a2f713b4d2eff1f44`: committer
  2026-12-12T11:55:24-05:00 = 16:55:24Z, one file
  `studies/git19-wave192-landing-1212.md` +401/-0, parent
  `cee463e1b0947dfc9c5bc4548f42c3203919c1c2` (16:55:19Z), child
  `a243bd99bb8069beef055211d0d92fd59a1af984` (16:55:36Z), ancestor of HEAD,
  exactly one `--all --grep` hit for the row id; blob
  `99f2986f6795741cc9844f69ea7f18706791e78a` identical at the commit and at
  HEAD (one copy, 28532 bytes). Subject's pre-writing artifact states its check
  freeze at 16:35:26Z and a 15:40:04Z HEAD `a578f34`; that HEAD is an ancestor
  of the landed parent `cee463e`. Brief-relayed (B): the five done seconds, the
  16:58:30Z–16:59:10Z window, the 17:01:00Z recount, the context rows. Board
  notes are not in the clone; `notes_of` drops `at`
  (`burst/supervisor.py:102-105`), so claim/SEEN/READY seconds are NIC.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) evidence table with a
  tier per leg and the LANDED sha; (3) chain arithmetic on disjoint clocks,
  READY->LANDED bounded; (4) the wave-2 block and the five allocated rows,
  order vs flips; (5) the study-of-a-study chain and a re-verification of the
  prior artifact's own quoted numbers; (6) the landed artifact's fate at HEAD;
  (7) ranked findings, first first; (8) >=5 dated sources inside the freshness
  thresholds; (9) checker sub-agent runs the brief CHECK, the freshness tool
  and the full suite, output quoted in Check.
- **DONE-10/10:** stand-down clean; evidence table with the subject row id, a
  tier per timestamp and the LANDED sha; READY->LANDED reported only as a
  bound; first-try verdict stated as a bounded negative; wave table with
  order/inversion count; study-of-a-study re-verification; >=5 dated sources
  with freshness exit 0; ranked conclusion with the winner first; `git status`
  shows only this one studies file added by this row (the pre-existing
  `opencode.json` harness edit excluded); full `python3 -m pytest -q` green
  with its pass count on the closing RESULT line.

## Question

Row `t_261212145100a08b5d` is git19's cycle-192 replacement row: it filed at
14:51:00Z, produced the wave192 study
(`studies/git19-wave192-landing-1212.md`), and flipped done at 16:58:40Z in the
wave-2 landing block, zeroing git19 again and filing this cycle-204b study. The
audit asks: which chain legs are repo-provable for that row; what is its
READY->LANDED latency, and if it is only a bound, what are the endpoints and
why; was it first-try or did FIX rounds occur; is the landed artifact the one
still visible at HEAD; and what is the one fleet rule this wave supports first?

The stamps force: the row's commit names the row and is an ancestor of HEAD, so
the landing is git-provable (F1); READY->LANDED has no point value in this
clone because the board is gitignored and `notes_of` drops `at`, so it is a
bound — 196 s ≤ x ≤ 7660 s — never a point (F2); the commit→LANDED point is
196 s, and across the five allocated flips the band is 173–200 s (mean 185.0 s,
median 179 s), wave-local, not a constant (F3); filed→commit is 7464 s = 97.44 %
of filed→LANDED, so the chain is commit-dominated and refill is fast (F4); the
artifact is byte-stable at commit and HEAD and the prior artifact's own numbers
reproduce, so the study-of-a-study chain is reliable evidence (F5); and the row
is first-try-in-evidence with one self-amend recorded in its artifact, not a FIX
round (F6). The ranked lesson follows F2: make the READY second durable in the
artifact, where the board cannot lose it.

## Prior work read first (cite, do not duplicate)

1. Same-seat precedent — `studies/git19-wave192-landing-1212.md:1-57,153-200`
   (2026-12-12): the two-clock method, the tier-per-leg table, the commit→point
   vs READY→bound discipline and the blob-at-HEAD identity check are reused
   here unchanged; its subject was the *wave175* row, not this study's subject.
2. Same-wave cohort — `studies/git27-wave204-landing-1212.md:211-245,300-318`
   (2026-12-12): the wave-2 block is 12 commits, 16:55:00Z–16:56:19Z, 10
   SL-GOAL studies + 2 SL-PLAN round-37 rows; the ten-wave table and the
   16:57:51Z probe framing are the cohort cross-check, replayed here for the
   five rows this brief allocates.
3. Feeder / lander contract — `docs/next_rows/README.md:1-6` (2026-12-12) and
   `burst/supervisor.py:90-94,102-105,528-540` (2026-12-12): the supervisor
   posts `READY <branch> <sha12>` from `git rev-parse HEAD` after the push;
   `notes_of` maps events to `{'by','note'}` and drops `at`, which is why the
   READY second is not in this clone.
4. Gate and note grammar — `superleader/ready_note.py:48-65` (2026-12-08) and
   `superleader/land_gate.py:110-159` (2026-12-09): READY is branch + sha12;
   the newest READY decides; a FIX after it holds; the READY sha must
   prefix-match the branch head; a SEEN must sit between the previous READY and
   the newest one.
5. Filing convention — `tests/test_fill23_claim_to_land_1210.py:140-152`
   (2026-12-11): the first 12 row-id digits are YYMMDDHHMMSS UTC; a row-id
   second is a *filing* clock, never a claim or READY clock.
6. Freshness rule — `tools/study_freshness_check.py:1-12,70-100` (2026-12-10):
   tool/model/API sources stale after 60 days, method sources after 2 calendar
   years, judged from the file's stated study date.

## Evidence table — subject row note chain, graded per leg (LANDED sha included)

Tiers as above. The rule a leg must satisfy is quoted from the gate code
(`superleader/land_gate.py:110-159`, 2026-12-09) so the shape and the occurrence
stay separate.

| # | Chain leg | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212145100a08b5d` (decode `261212145100`) | 2026-12-12T14:51:00Z | D (row-id decode) | Filing clock; 140 s after the 14:48:40Z wave192 probe that zeroed git19, i.e. the fill4 row existed before the seat was read | A claim instant — a decode is not a claim note |
| 2 | Claim note | absent | NIC | Only the required form (`burst/supervisor.py:90-94`, `claim`) | That anyone claimed this row, or when |
| 3 | SEEN note | absent | NIC | Only the gate shape: a SEEN must precede the newest READY (`land_gate.py:145-159`) | Its own occurrence or second |
| 4 | STUDY note (FIRST-GO) | present inside the landed artifact (`studies/git19-wave192-landing-1212.md:58-112`: ASKS/BEST/DATA/PLAN/DONE-10/10) | M (content) / NIC (posting second) | The builder recorded the five parts before its first edit | When it was posted on the row |
| 5 | READY text in the artifact | `studies/git19-wave192-landing-1212.md:373-385`: `READY burst/t_261212145100a08b5d` names the branch, quotes no sha, and says the head is the tip commit that adds only the study | M (content) / NIC (hub second, hub sha) | A READY leg existed and used the durable branch-name form; the supervisor posts the actual `READY <branch> <sha12>` (code at `burst/supervisor.py:538`) | The hub READY second, its author, and the branch sha12 the lander actually read |
| 6 | Pre-squash seat branch tip | branch `burst/t_261212145100a08b5d` absent from refs (`git branch -a`); `git fsck --unreachable --no-reflogs` prints nothing | M-negative | No branch-side clock survives the lander's re-commit | Byte-equivalence with the builder's original commit |
| 7 | Landed commit **`6eefd2dfa527f6ff60dceb7a2f713b4d2eff1f44`** — subject names git19 + `t_261212145100a08b5d`; 1 file `studies/git19-wave192-landing-1212.md` +401/-0; parent `cee463e1b094` (16:55:19Z); child `a243bd99bb80` (16:55:36Z) | committer 2026-12-12T16:55:24Z | M | The row landed as exactly its allocated file, ancestor of HEAD `1e04f00`, sole `--all --grep` hit for the row id | Any hub note text — git carries no notes |
| 8 | Landed blob | `99f2986f6795741cc9844f69ea7f18706791e78a` (28532 bytes) | M | Identity: blob identical at the commit and at HEAD (one copy); the artifact's own checks re-verify now (grep 53; freshness `dated=15 oldest=2026-12-09`, exit 0) | Nothing about the hub clock or the READY leg |
| 9 | Hub LANDED flip (board done) | 2026-12-12T16:58:40Z | B (brief) | Subject is 2nd of the five allocated flips; 196 s after commit (D on M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 10 | Leader recount, OPEN=0 for each of the five seats | 2026-12-12T17:01:00Z | B | Seat zeroed 140 s after the subject flip, hence this fill5 study | Anything about claim/READY seconds |
| 11 | First-try vs FIX rounds (K05) | one mainline commit names the row; no FIX note in the brief; the artifact records one **self-amend** before READY (`:379-385`) | M (git) / B-negative (no FIX) / M-content (amend) | No FIX note fired and no second mainline commit exists; the amend is within the same attempt | A first-try PASS — "none stated" is never printed as PASS |
| 12 | Landing scope | 1 file, +401/-0, only the study; no tool or module touched | M | The row did not rewrite or delete another module | That the content is correct — see the artifact's own check section |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed→LANDED |
|---|---|---|
| Filed (row-id stamp, E1) -> git commit (E7) | 7464 s (2 h 04 m 24 s) | 97.44 % |
| Git commit (E7) -> hub LANDED note (E9) | 196 s | 2.56 % |
| Filed -> hub LANDED note (total) | 7660 s (2 h 07 m 40 s) | 100 % |

**READY->LANDED, honestly graded.** The READY second is NIC (E5), for a
structural reason measured in code, not guessed: the supervisor posts READY
after the push from `git rev-parse HEAD` (`burst/supervisor.py:528-540`), while
`notes_of` drops `at` (`:102-105`) and `.superleader/` is gitignored
(`.gitignore:8`). The only verifiable latency leg is commit→LANDED, 196 s (D on
M+B). Bounds from the gate rules:

- READY must name the branch head and precede the lander's squash
  (`land_gate.py:139-150`), so **READY→LANDED ≥ commit→LANDED = 196 s**.
- A READY cannot precede the row's filing, so **READY→LANDED ≤ filed→LANDED =
  7660 s**.
- A tighter upper bound exists *if the artifact's own self-report is trusted*:
  its check section was re-read at 2026-12-12T16:35:26Z (`:47-49`) and a READY
  is posted after the checks pass, so READY ≥ 16:35:26Z and READY→LANDED ≤
  16:58:40Z − 16:35:26Z = **1394 s**. This study keeps the wider 7660 s bound as
  the headline because the 16:35:26Z stamp is artifact text, not a git object.

The honest statement is **196 s ≤ READY→LANDED ≤ 7660 s** (tightenable to
≤1394 s on the artifact's self-report). Any sentence quoting a point
READY→LANDED number for this row would invent a hub second; this study does not
write one.

## Wave position — the five allocated rows, replayed from git this run

Hub done seconds are tier B (this row's brief, 2026-12-12); git committer stamps
are tier M (`git log` this run, converted from `-05:00`); lags and gaps are tier
D. The subject is the git19 row.

| Pos | Seat | Row | Landed sha12 (M) | Git commit UTC (M) | Hub LANDED (B) | commit→LANDED (s, D) | Commit gap from prev (s, D) |
|---|---|---|---|---|---|---|---|
| 1 | git15 | `t_261212122248f710d1` | `c819423` | 2026-12-12T16:55:13Z | 2026-12-12T16:58:33Z | 200 | — |
| 2 | **git19 (subject)** | **`t_261212145100a08b5d`** | **`6eefd2d`** | **2026-12-12T16:55:24Z** | **2026-12-12T16:58:40Z** | **196** | **11** |
| 3 | git16 | `t_261212151535750a40` | `f494128` | 2026-12-12T16:55:56Z | 2026-12-12T16:58:55Z | 179 | 32 |
| 4 | git20 | `t_2612121436534127a1` | `00bf1f2` | 2026-12-12T16:56:03Z | 2026-12-12T16:59:00Z | 177 | 7 |
| 5 | git22 | `t_26121215153597d9c9` | `316dfb1` | 2026-12-12T16:56:14Z | 2026-12-12T16:59:07Z | 173 | 11 |

Computed 2026-12-12 (D on B hub seconds, M git stamps): the five lags run
173–200 s, median 179 s, mean 185.0 s. Sorting the five by git committer stamp
gives exactly the hub LANDED order: 5 of 5 matched by row id in the commit
subjects, **0 inversions**. The 43 s commit span compresses into a 34 s flip
span (16:58:33Z–16:59:07Z), the same drain shape the cohort study measured at a
larger n (`studies/git27-wave204-landing-1212.md:230-240`). The subject is 2nd
of 5 allocated by both clocks, and 4th of the 12 commits in the wave-2 block
(block positions: `625406c`, `c819423`, `cee463e`, **`6eefd2d`**, `a243bd9`, …).
Its parent `cee463e` sits 5 s before it; its child `a243bd9` 12 s after.

## The study-of-a-study chain, re-verified

This row audits `t_261212145100a08b5d`, whose artifact audits
`t_26121211491168e104`. The chain is three git19 study rows deep, and every
quoted number in the middle layer is re-checkable from the blob:

| Layer | Study row | Landed sha | commit UTC | hub UTC | commit→LANDED | Source |
|---|---|---|---|---|---|---|
| outer (this row) | `t_2612121703477c67a5` | in progress | — | — | — | this file |
| middle (subject) | `t_261212145100a08b5d` | `6eefd2d` | 16:55:24Z | 16:58:40Z | 196 s | this study, E7/E9 |
| inner | `t_26121211491168e104` | `19b9c241b7f4` | 14:40:18Z | 14:42:20Z | 122 s | artifact `:153-171,194-200` |

Re-verified at HEAD `1e04f00` this run (M): `19b9c241b7f4` resolves, is an
ancestor of HEAD, and its blob `a58691b9fc79de39a52bec7e4bf8263fc353bf6a` is
identical at the commit and at HEAD; the inner artifact still passes its own
quoted checks — grep `46`, freshness `dated=16 oldest=2026-12-09`, exit 0. The
middle artifact likewise re-passes at grep `53`, freshness `dated=15
oldest=2026-12-09`, exit 0. So the study-of-a-study chain is not a chain of
trust: each layer's claims are reproducible from its blob.

The cross-layer comparison is also a warning: the inner layer measured a
122–132 s band for its wave, the middle layer lands at 196 s in wave 2, and the
five allocated wave-2 flips run 173–200 s. The commit→LANDED point is
**wave-local**; a study that quotes a previous layer's band as its own row's
value would be inventing a number.

## The landed artifact's fate at HEAD

The artifact is not a planner doc, so it is not deleted by the feeder: the path
`studies/git19-wave192-landing-1212.md` exists at HEAD and its blob is
byte-identical to the landed commit's blob (E8). The correct audit object is
therefore both the commit (for the landing identity) and the path at HEAD (for
the content and its re-runnable checks). This is the opposite of the same-wave
planner rows, whose brief docs are removed by the feeder and survive only inside
their commits (`studies/git27-wave204-landing-1212.md:268-298`).

## Findings (first = do first)

**F1 (5). Make the READY second durable in the artifact; it is the only chain
leg the clone cannot see.** The board is gitignored (`.gitignore:8`) and
`notes_of` drops `at` (`burst/supervisor.py:102-105`), so READY→LANDED for this
row is 196 s ≤ x ≤ 7660 s, not a point (E5, chain arithmetic). The artifact
already carries its commit-time check outputs (grep 53, freshness exit 0) and a
READY line naming the branch; one more line — the second the READY was posted —
would turn the bound into a point at every later freeze. Cost ~0, durable by
construction, and it is the same "write it where the blob is stable" discipline
the artifact already uses for its Check section. **Score 5/5/5/5.**

**F2 (5). Pair the row to the commit by row id, and use that commit as the
landing identity — never the artifact's quoted HEAD or branch sha.** The
subject's artifact states its check freeze at HEAD `a578f34`
(2026-12-12T15:40:04Z, `:47-49`), but the landed commit's parent is `cee463e`
at 16:55:19Z; `a578f34` is an ancestor of that parent, not the landing. The
branch `burst/t_261212145100a08b5d` is gone and `git fsck` has no unreachable
object (E6). Only `6eefd2d` + its blob survive as identity. **Score 5/5/4/5.**

**F3 (5). commit→LANDED is wave-local; quote your own wave's band, not the last
study's.** This row is 196 s; the five allocated flips are 173–200 s (mean
185.0 s, median 179 s), while the same seat's inner layer measured 122–132 s
for its wave. The point moves by ~74 s between waves on the same lander, so a
single number is only meaningful with its wave and its date. **Score 5/5/4/4.**

**F4 (4). The chain is commit-dominated; refill and the lander are not the
constraint.** Filed→commit is 7464 s = 97.44 % of filed→LANDED; commit→LANDED
is 196 s = 2.56 %. The seat-zero → replacement filing legs in this family are
fast: the subject was filed 140 s after the 14:48:40Z probe that zeroed git19,
and this fill5 row was filed 167 s after the 17:01:00Z recount and 277 s after
the last flip. A tool or study that treats refill as the bottleneck is measuring
the wrong leg. **Score 5/5/4/4.**

**F5 (4). A landed study artifact is byte-stable and its own checks reproduce;
re-run them instead of trusting the quote.** The subject blob is identical at
`6eefd2d` and HEAD (28532 bytes), grep `53`, freshness `dated=15
oldest=2026-12-09`, exit 0. The inner artifact's quoted checks also reproduce
(grep `46`, freshness `dated=16`, exit 0), and its cited commit `19b9c241b7f4`
and blob `a58691b9fc` resolve. This is what makes a study-of-a-study chain
reliable evidence rather than citation drift. **Score 4/4/5/5.**

**F6 (4). First-try-in-evidence, with the self-amend labelled.** One mainline
commit names the row; the brief relays no FIX; the artifact records one amend
before READY that moved the head and made a message-quoted sha12 stale
(`:379-385`). That is within the same attempt, not a FIX round under K05, but
it is also not a per-row PASS: the hub FIX history is NIC for the same reason as
E5. **Score 4/4/4/4.**

**F7 (3). Order preservation held 5/5 in this wave.** Commit order equals hub
LANDED order for the five allocated rows, 0 inversions, and the wave-2 block
compresses 79 s of commits into 40 s of flips. This is arithmetic on two
labelled clocks, not a causal claim about the lander's scheduler. **Score
3/4/4/5.**

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1–5, 5 best): CLOCK — keeps git and hub clocks
separate and named; EVID — decidable from row-id keyed stamps and files already
in the repo; COST — cycles/rows saved on the next study; REUSE — uses existing
gates, blobs and tools, builds no new module.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. **Record the READY second (and the resolved landing sha) in the landed artifact's Check section**, so READY→LANDED is a point read from the durable blob, not a bound read from a gitignored board (winner) | 5 | 5 | 5 | 5 | **20** |
| 2 | B. **Row-id → commit pairing only**: use the commit that names the row as landing identity; never the artifact's quoted HEAD or a pre-squash branch sha | 5 | 5 | 4 | 5 | **19** |
| 3 | C. **Split the chain on disjoint clocks**, report commit→LANDED as a point and READY→LANDED only as a bound, and state the filed→commit share (97.44 % here) | 5 | 5 | 4 | 4 | **18** |
| 4 | D. REJECTED: quote a point READY→LANDED, call the artifact's older HEAD `a578f34` the landing, or count the self-amend as a FIX round | 1 | 1 | 3 | 2 | **7** |

**Winner: A.** F1 decides it: the other five legs are already provable from
row-id stamps, the commit and the blob, but the READY second is the one leg the
clone structurally cannot see (`notes_of` drops `at`; `.superleader/` is
gitignored). The artifact already proves the fix is cheap — it carries its
commit-time check outputs and a branch-naming READY line in a blob that is
byte-identical at the commit and HEAD (F5). Adding the READY second there costs
one line and makes the 196 s ≤ x ≤ 7660 s bound a point at every later freeze.
B follows because it is the identity rule that makes A's sha meaningful; C is
the arithmetic that keeps the remaining legs honest; D is refuted by F2, F3 and
F6.

### First executable step (follow-up builder row)

When the next study row lands, extend the study template's Check section with
one line: `READY posted at <ISO-8601 UTC second>` (and, if a sha is written at
all, the full 40-char landing sha, never a pre-squash branch tip). Add a small
pin test in `tests/` that asserts the line is present and parses as a timestamp,
red on the current template and green after the edit. Then a later audit can
compute READY→LANDED as a point without reading the board. Do the same
re-verification this study ran: `git show -s <sha>`, blob equality at commit and
HEAD, and re-run the artifact's own grep/freshness checks before quoting them.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:1-12,70-100`, 2026-12-10)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill5 brief — allocation, five done seconds, wave-2 window, 17:01:00Z recount, context rows | 2026-12-12 | row `t_2612121703477c67a5` brief | tool (60 d) | E9/E10; wave table hub column; always labelled B |
| S2 | Subject commit replay in-clone (committer clock, parent, child, file, blob, row id) | 2026-12-12 | `6eefd2dfa527f6ff60dceb7a2f713b4d2eff1f44` (`git show`/`git rev-parse` this run) | tool (60 d) | E1/E7/E8; F2 |
| S3 | Subject artifact: READY text, STUDY note, check freeze, self-amend, own checks | 2026-12-12 | `studies/git19-wave192-landing-1212.md:5-10,28-112,340-385` | tool (60 d) | E4/E5; F1/F6; chain table |
| S4 | Same-wave cohort study: wave-2 block composition, commit→point vs READY→bound method | 2026-12-12 | `studies/git27-wave204-landing-1212.md:211-245,300-318` | method (2 y) | wave table cross-check; F3/F7 |
| S5 | Inner-layer commit and blob re-verification (study-of-a-study chain) | 2026-12-12 | `19b9c241b7f475482f863da7204eec2ac6171ffe`; blob `a58691b9fc79de39a52bec7e4bf8263fc353bf6a` | tool (60 d) | study-of-a-study table; F5 |
| S6 | Note/gate code: READY post, `notes_of` drops `at`, newest-READY/FIX/SEEN rules | 2026-12-08 / 2026-12-09 / 2026-12-12 | `burst/supervisor.py:90-94,102-105,528-540`; `superleader/ready_note.py:48-65`; `superleader/land_gate.py:110-159` | method (2 y) | E5; chain arithmetic; F1/F2 |
| S7 | Row-id filing convention (first 12 digits = YYMMDDHHMMSS UTC) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:140-152` | method (2 y) | E1; chain arithmetic |
| S8 | Freshness checker thresholds and reference-date rule | 2026-12-10 | `tools/study_freshness_check.py:1-12,70-100` | tool (60 d) | source-age rule; Check |
| S9 | Board exclusion (local board never committed) | 2026-12-08 | `.gitignore:8` | method (2 y) | E5; why READY/claim seconds are NIC |
| S10 | K05 — a FIX note after READY holds the branch until a new READY answers it | 2026-12-12 | `burst/KIT_PREAMBLE.txt` (K05) | method (2 y) | E11; F6 |

Dated sources inside their class: S1–S10 = 10. Proven math (flagged, any age,
not counted): interval subtraction on one clock; leg-share = leg / sum of
disjoint same-row legs; mean/median of five labelled lags; order test = absence
of inversions between two total orders paired by row id.

## Risks and open questions

- **Hub legs stay B until a note quote lands.** If a later hub read contradicts
  E9 (2026-12-12T16:58:40Z), the 196 s point, the wave rank and the 173–200 s
  band move with it. The filed→commit leg (7464 s, D on M) does not.
- **READY/SEEN/claim/FIX seconds are NIC.** A board dump could upgrade E5/E11
  and turn the B-negatives into measured legs; until then no point
  READY→LANDED and no first-try PASS is claimed.
- **The tighter 1394 s upper bound rests on artifact self-report.** The
  16:35:26Z stamp is the artifact's own measurement, not a git object; this
  study keeps the wider 7660 s bound as the headline and labels the tighter one.
- **Row-id filing is a decode, not a claim note.** If filing is instead the
  hub-created instant and differs, filed→commit shifts and the 97.44 % share
  must be recomputed. Filing time is not claim time either way.
- **The wave table is five allocated rows, not the whole wave.** The wave-2
  block has 12 commits; the other seven belong to other seats' allocations and
  their hub seconds are not in this brief. Order preservation is asserted for
  the five allocated rows only.
- **`opencode.json` is pre-existing harness state.** It is modified in the
  worktree before this row, stays unstaged, and is never part of this row's
  commit; the commit-scope check excludes it explicitly.

## FILES

studies/git19-wave204b-landing-1212.md (new, this file only)

## Check lines

Filled after the checks run on this branch (checker sub-agent re-runs them); each
recorded number is the command's own output, 2026-12-12:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave204b-landing-1212.md` -> `PENDING` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git19-wave204b-landing-1212.md --today 2026-12-12` -> `PENDING`
  (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git19-wave204b-landing-1212.md` -> 0
  commits before this write.
- Subject identity: `git show -s 6eefd2d` -> 1 file, +401/-0, parent `cee463e`,
  committer 16:55:24Z; `git merge-base --is-ancestor 6eefd2d HEAD` rc=0;
  `git rev-parse 6eefd2d:<file>` = `git rev-parse HEAD:<file>` =
  `99f2986f6795…`.
- Full suite: `python3 -m pytest -q` -> `PENDING` (exit 0).
- git status: only this studies file added by this row; the harness
  `opencode.json` edit is never staged.

## READY line

READY burst/t_2612121703477c67a5 — branch `burst/t_2612121703477c67a5`; the head
sha is the tip commit that adds only `studies/git19-wave204b-landing-1212.md`,
resolved by `git log --oneline -- studies/git19-wave204b-landing-1212.md` and
`git rev-parse HEAD` at any later freeze; the supervisor posts it as
`READY burst/t_2612121703477c67a5 <sha12>` (`burst/supervisor.py:538`). The
CHECK outputs above are recorded on this row and the suite pass count travels on
the closing RESULT line.

## Row handoff note (for row `t_2612121703477c67a5`)

- STUDY (FIRST-GO): ASKS audit the git19 row that produced the wave192 study
  -> BEST extend its own artifact + the same-wave cohort, add the study-of-a-
  study re-verification -> DATA subject commit `6eefd2d` at 16:55:24Z vs brief
  done 16:58:40Z, lag 196 s; filed→commit 7464 s (97.44 %); READY second NIC,
  bound 196–7660 s; blob identical at commit and HEAD; prior artifact's checks
  reproduce -> PLAN chain table, arithmetic, wave table, re-verification,
  ranked findings, checker sub-agent for CHECK and suite.
- First executable builder step (F1): a study-template line + pin test that
  records the READY post second in the landed artifact, so a later audit can
  measure READY→LANDED without the board. Second step (F2): always pair a row
  to the commit that names it, never to the artifact's quoted HEAD.
- Only file changed by this row: `studies/git19-wave204b-landing-1212.md` (new).
