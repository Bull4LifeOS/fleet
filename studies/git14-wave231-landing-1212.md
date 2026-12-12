# git14 wave231 landing 2026-12-12: the fill11 drain of 12 is READY-FIFO (55/55 concordant, 0 inversions), git14's own fill2c row t_2612122000539ec22a closes to a MEASURED READY->LANDED of 1100 s — 858 s of it READY->commit lander queue and 242 s sweep — and READYing first in the queue tripled the wait

Slug: `git14-wave231-landing-1212` · Study date: 2026-12-12 · Seat: git14 ·
Subject row: `t_2612122000539ec22a` (SL-GOAL fill2c, cycle218c replacements —
this seat's own just-landed row, hub done 2026-12-12T22:14:44Z, **first flip**
of the wave231 drain) · This row: `t_2612122219286877cc` (SL-GOAL fill11,
cycle231 replacements, filed 2026-12-12T22:19:28Z decoded).

FILES: studies/git14-wave231-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git14-wave231-landing-1212.md` was absent in this worktree
  (`ls` exit 2) and `git log --all --oneline --
  studies/git14-wave231-landing-1212.md` returned 0 lines, so no sibling row
  landed this file first. `ls studies | grep -c wave231` = 0 (no wave231 study
  from any seat yet); re-measured after this row's last commit, every `--all`
  hit for this path is one of this row's own four commits, which confirms the
  stand-down rather than weakening it. This seat does not stand down.
- The subject row's landing is clean: exactly one mainline commit per row id for
  all twelve commits of this drain (`--all --grep` = 1 each, this run), one file
  per commit, and this brief names no FIX round for any of the eleven seats it
  lists. The subject's own landed artefact
  `studies/git14-wave218c-landing-1212.md` carries its row note with branch
  `burst/t_2612122000539ec22a` and evidence sha `e70289f4…` (in-blob), so no
  brief-not-readable / BRIEF-MIRROR wait applies to this seat; the brief's
  BURST 404-mirror claimed-stuck rows (fill10/fill3d/fill13 briefs) and the
  git26 fill7 BURST rc0 stall-cut at 22:06:50Z are other rows, cited and not
  re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration (provider/model written by this seat's environment before
  this row's first edit), never staged by this row — the same edit recorded
  in-tree by this seat's last three cuts (`studies/git14-wave218c-landing-1212.md:23-25`,
  `studies/git14-wave207-landing-1212.md:20-22`).

Brief CHECK red first (2026-12-12, before this write): `grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave231-landing-1212.md` exits 2
(no such file). The measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Wave231 drain, git clock (tier M, this run): commits 22:10:42Z-22:12:17Z
  (95 s commit span), twelve commits, contiguous in first-parent order
  (`3a08b5a..3d33a76`, each commit's parent the previous row's commit).
- Wave231 drain, hub clock (tier B, this brief): hub done 22:14:44Z-22:15:21Z
  (37 s hub span), eleven seats, the subject first at 22:14:44Z and git32 last
  at 22:15:21Z.
- Leader recount after the wave (tier B): probes 22:14:18Z and 22:16:43Z,
  OPEN=0 on each of the eleven seats. Both seconds are stated as seconds in this
  brief, so the note->probe legs below are arithmetic, not minute-class bounds.
- Clone HEAD freeze: `d419ab76626c1807884f75edb92e390739c2475a`, committer
  2026-12-12T17:26:07-05:00 = 22:26:07Z (git, tier M); every M cell below was
  read at that HEAD. Audit freeze 2026-12-12T23:06Z (`date -u`, this run, after
  this file was first written).
- My own row filed 2026-12-12T22:19:28Z (row-id decode, tier D) — 6 m 39 s
  (399 s) before this clone's HEAD committer, and 4 m 44 s (284 s) after the
  first hub flip, which is why this study exists.
- Everything below is true only at its stated freeze. The brief's other open-row
  context (BURST rows still claimed on 404-mirror with fill10/fill3d/fill13
  briefs; git26's fill7 row on a BURST rc0 stall-cut at 22:06:50Z staying open
  for the lead; scoped landed >=997, cycle231; the fill's stated restore target
  open >=50 and every-seat >=1) is brief tier B at the 22:16:43Z probe, quoted
  and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`, this checkout) names
`tools/test_study_door.py` as this note's check; that path does not exist here
(`find tools tools_dev -name '*study*'` returns only `study_freshness_check.py`,
this run), so per in-tree precedent
(`studies/git14-wave218c-landing-1212.md:51-58`, `studies/git14-wave207-landing-1212.md:49-57`)
the note ships inside the deliverable. It is not claimed that the named door
test passes.

- **ASKS:** fill11 git14 allocation: audit this seat's own just-landed row
  `t_2612122000539ec22a` (hub done 2026-12-12T22:14:44Z) from hub row/note
  evidence to dated sources plus one ranked conclusion: its note chain
  (claim/pulse flip -> SEEN+READY -> LANDED at/sha), READY->LANDED latency,
  first-try vs FIX-rounds, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Common audit asks on top: the row's own note chain with
  timestamps plus the LANDED sha, the READY->LANDED latency, first-try or
  FIX-rounds. One new file, this slug; nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own landed artefact
  `studies/git14-wave218c-landing-1212.md` (commit `3a08b5a`, this drain)
  already fixed this seat's tier labels, evidence-table, two-clocks and
  decidable-bound forms, and its rule 1 asked for exactly the datum this brief
  now carries: per-row clock lines at landing. The gap this cut fills is that
  the brief states hub-side note **seconds** for the fill11 rows
  (pulse flip, SEEN+READY, LANDED), so this seat's READY->LANDED stops being a
  bound for the first time in five cuts, and the drain's ordering question —
  which the wave207 cut had to grade as 13/15 filing-age inversions with claim
  seconds NIC — is now decidable against READY order with 55 pairs of stated
  seconds. No new tool; the cohort table below is this seat's existing
  house form, one row wider.
- **DATA:** Measured this run at HEAD `d419ab7` (committer 22:26:07Z). Subject
  commit `3a08b5a21183d61fac5370d26b57edd7cb898169` (committer
  2026-12-12T22:10:42Z), parent `66e15b6`, one file
  `studies/git14-wave218c-landing-1212.md` +446/-0, blob
  `d694e0b67a32b4cf93deff8356105ca95cbbacfa` identical at the sha and at HEAD,
  ancestor of HEAD (exit 0), exactly one `--all --grep` hit for the subject row
  id. Eleven sibling commits of the same drain, all one-file and one-hit
  (`629e4e1`, `0340e38`, `6e65602`, `f7e9a0f`, `a117055`, `190c64a`, `60b43ae`,
  `bbda4ad`, `5ce9b4c`, `91db2a8`, `3d33a76`). The subject's READY-named sha
  `e70289f4d673cf3bd5b9f68c63611162694a4496` is unreachable (`git cat-file -t`
  fatal, this run), as is every pre-squash seat branch. Row-id decodes: first 12
  digits as YYMMDDHHMMSS UTC (method `tests/test_fill23_claim_to_land_1210.py`,
  decode validated 2026-12-10). Hub seconds come from this brief only — the
  board is hub-side, the one local board path is gitignored (`.gitignore:7-8`),
  and in-tree `notes_of` drops note `at` (`burst/supervisor.py:102-106`) — so
  every hub second is tier B, never re-measured here.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the subject's
  identity five ways — done in DATA; (3) build the twelve-row cohort table
  (git order, hub seconds, filed decodes) from one measured script; (4) grade
  the subject's chain per leg with a tier per cell; (5) compute the legs and
  the cohort statistics (READY-order concordance, filing-age concordance, the
  band, the READY->LANDED distribution) and state the drain-start model with its
  residuals; (6) findings F1-F8, ranked conclusion, sources, then CHECK +
  freshness + full suite; (7) reader + checker sub-agents for the read-back and
  the run, per this row's working rules.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave231-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell, LANDED second 22:14:44Z (B) with the landing sha
  identified five ways (M); READY->LANDED stated as the measured 1100 s (B,B)
  with its 858 s READY->commit term and the prior cuts' bound form retired;
  cohort table 12 rows with git order, hub order, both spans and the band;
  >=5 dated sources inside thresholds (freshness exit 0); ranked conclusion
  winner first; every commit this row made touches this one studies file only,
  and `git status --porcelain` then shows nothing but the pre-existing unstaged
  harness `opencode.json` edit; full suite green with its count on the READY note.

## Question

The subject row is this seat's own fill2c row, READY at 2026-12-12T21:56:24Z
(brief) and flipped done at 2026-12-12T22:14:44Z (brief) as the first flip of a
twelve-commit drain whose git clock ran 22:10:42Z-22:12:17Z and whose hub clock
ran 22:14:44Z-22:15:21Z. What is its true note chain, what is its honest
READY->LANDED, was it first-try, and what does a drain whose READY seconds are
all stated say about ordering a landing pass and about the wait a row pays for
READYing first?

Answer, up front: the landing is on main and verified five ways (F1); the chain
is complete for the first time on this seat — pulse flip 21:17:02Z, SEEN+READY
21:56:24Z, commit 22:10:42Z, LANDED 22:14:44Z, all four stamped, only the claim
second inside the flip leg unpinned (F2); **READY->LANDED is a measured
1100 s (18m20s), not a bound**, and 858 s of it is READY->commit queue wait
against a 242 s sweep, so the earlier cuts' habit of quoting commit->note as the
latency understates it 4.5x (F3); the row is **first-try** on the git clock —
one mainline commit, one file, no FIX leg named for any of the eleven seats (F4);
**the pass is READY-FIFO, 55/55 concordant and 0 inversions against commit
order, while filing age anti-orders it 43/66** — so a row's position in a drain
is set by when it READYs, not when it was filed (F5); and READYing first in
this drain tripled the wait (1100 s vs the drain's 369-379 s for the last two
rows), because the sweep is allocated in commit order and falls 242 s -> 184 s
while the queue wait is set by the drain cadence (F6). The load-bearing rule
stays this seat's rule 1 for the **fifth** consecutive cut — stamp one clock
line per landed row at landing (F7) — but this brief proves the payoff is
already arriving: with hub seconds in the brief, every leg below is arithmetic
instead of a bound.

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured: commit objects read this run at HEAD
`d419ab7`, clone freeze 22:26:07Z), **B** (brief-relayed: this row's fill11
brief; the hub board is not in this clone), **D** (derived: row-id first 12
digits as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py`,
or stdlib `datetime` subtraction on labelled inputs), **B-text** (quoted by a
file inside this clone) or **NIC** (searched for, not found; never interpolated).
Two clocks are kept apart throughout: `commit_at` (committer UTC, M) and
`note_at` (hub note, B). Landing equivalence is tested five ways: `--all --grep`
hit count, `git show` stat, `merge-base --is-ancestor`, blob hash at the sha vs
at HEAD, and parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612122000539ec22a` (id digits `261212200053`) | 2026-12-12T20:00:53Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Pulse flip to todo | 2026-12-12T21:17:02Z | B (brief) | The row became todo 1h16m09s after filing | Whether the flip is the claim event or a queue entry — the brief text does not separate them |
| 3 | SEEN note | not separated from READY in this brief; the brief states one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 21:56:24Z | The SEEN's own second |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git14-wave218c-landing-1212.md:60-114`) | B-text (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the kit's named door test ran — `tools/test_study_door.py` is absent in this checkout |
| 5 | READY note (at/by/sha) | **at 2026-12-12T21:56:24Z** (B); by the git14 seat; branch `burst/t_2612122000539ec22a`, sha `e70289f4d673cf3bd5b9f68c63611162694a4496` (in-blob line of the landed file) | B (at) / B-text (document); the sha is unreachable (`git cat-file -t` fatal, this run) | The row self-flagged READY with a named branch sha, 14m18s before its landed commit | The live branch head it named, or byte-equality against the dead branch |
| 6 | FIX round(s) after READY (K05) | none named in this brief for this row; no second commit for the row id in the clone | B negative / M negative | No hold condition fired for this row at the 23:06Z freeze | A first-try PASS by itself — see F4 for the full evidence set |
| 7 | Landed commit naming seat git14 + row id | **`3a08b5a21183d61fac5370d26b57edd7cb898169`**, exactly one `--all --grep` hit, committer 2026-12-12T22:10:42Z, parent `66e15b6`, drain position 1 of 12, one file `studies/git14-wave218c-landing-1212.md` +446/-0 | M | This drain's landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `d694e0b67a32b4cf93deff8356105ca95cbbacfa` identical at `3a08b5a:studies/git14-wave218c-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — PASS-ID, not PARTIAL-NOTE | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | Pre-land seat branch | branch `burst/t_2612122000539ec22a` gone (no local or remote-tracking ref matches `*200053*` or `*e70289f*`); the READY-named sha is unreachable | M (absence) | The seat branch was pruned after the squash | The pre-squash tip commit — NIC (E5 shape) |
| 10 | Hub LANDED flip | 2026-12-12T22:14:44Z — **first flip** of the drain (git32 last at 22:15:21Z) | B (brief) | Position on the hub clock; commit->note 242 s (D, F3) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `3a08b5a` | NIC (note) / M (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed` (exit 0), recorded in the landed file's own row note | B-text (in blob) | The row landed green; pre-land FIX-rounds would have shown as second commits or a hold — none exist | A count at an arbitrary later commit, though the identical counts reproduce at this clone's HEAD this run (F4) |
| 13 | Leader OPEN=0 probes | 22:14:18Z and 22:16:43Z (both stated as seconds) | B | The seat was zeroed by this wave, hence this fill11 study exists; the 22:14:18Z probe precedes the earliest stated flip by 26 s and cannot be this wave's observation probe (F7) | The probes' scope, or any claim/READY second beyond row 5 |
| 14 | Audit freeze for this study | HEAD `d419ab7` committer 22:26:07Z; audit freeze 23:06Z | M | The state every M cell above was read at | Any hub-side state after 22:15:21Z |

Read strictly: rows 7-8 are the strongest facts (M). Row 5's READY second is tier
B, so 1100 s is a **measured** span on two stated seconds, not a replay — and
both seconds are the brief's, which is exactly the datum rule 1 of the last four
cuts asked to be exported at landing. Hub note text is NIC throughout; nothing
hub-side was re-measured in this clone.

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> pulse flip to todo (1 -> 2) | 4569 s (1h16m09s) | D -> hub note (B) | D; claim wait / queue wait before the row was picked up |
| pulse flip -> SEEN+READY (2 -> 5) | 2362 s (39m22s) | hub note (B) -> hub note (B) | D; the seat's work interval on this row |
| READY -> landed commit (5 -> 7) | **858 s (14m18s)** | hub note (B) -> committer (M) | D; pure lander-side queue + apply wait — the subject READY'd FIRST of the twelve and still waited 858 s |
| landed commit -> LANDED note (7 -> 10) | **242 s (4m02s)** | committer (M) -> hub note (B) | D; the sweep leg for drain position 1 of 12 |
| **READY -> LANDED (total, 5 -> 10)** | **1100 s (18m20s)** | hub note (B) -> hub note (B) | **measured** — no interior NIC leg, because this brief states both seconds |
| filed -> LANDED note | 8031 s (2h13m51s) | D -> hub note (B) | D; a total, not a work time |
| filed -> landed commit | 7789 s (2h09m49s) | D -> committer (M) | D |
| LANDED note -> leader probe (22:16:43Z) | 119 s (1m59s) | hub note (B) -> hub probe (B) | D; exact, because the probe second is stated |
| LANDED note -> leader probe (22:14:18Z) | -26 s (probe PRECEDES the flip) | hub note (B) -> hub probe (B) | D; the anomaly named in F7 |
| landed commit -> clone HEAD committer (22:26:07Z) | 925 s (15m25s) | committer (M) -> committer (M) | M-derived; a mirror-lag ceiling only, not a point |

The **242 s is not READY->LANDED**. It is the sweep leg after the lander's
squash commit, decomposing as 95 s (drain allocation: commit 22:10:42Z against
drain end 22:12:17Z) + 147 s (drain end -> the first hub note, 22:14:44Z). The
true READY->LANDED adds the 858 s the row spent READY before its commit, which
is 3.5x the sweep. The subject row's own cut named this exact pooling trap when
it audited wave207 (`studies/git14-wave207-landing-1212.md:264-274`) and closed
its own chain as a bound because its READY second was NIC; this cycle's brief
carries the second, so the trap is now decidable rather than arguable.

## Cohort — the wave231 drain, 12 commits, contiguous (M; hub seconds B)

| Pos (git, first-parent) | Seat | Row id | Fill | Landed artefact | Commit | Committer UTC | SEEN+READY (B) | Hub LANDED (B) | commit->note (D) | READY->commit (D) | READY->LANDED (D) | filed (D) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **git14** | **t_2612122000539ec22a** | fill2c | `studies/git14-wave218c-landing-1212.md` | `3a08b5a` | 22:10:42Z | 21:56:24Z | **22:14:44Z** | **242 s** | 858 s | **1100 s** | 20:00:53Z |
| 2 | git13 | t_261212201808471538 | fill1g | `studies/git13-wave220-landing-1212.md` | `629e4e1` | 22:10:46Z | 21:56:41Z | 22:14:47Z | 241 s | 845 s | 1086 s | 20:18:08Z |
| 3 | git25 | t_2612121930168f24d9 | fill19 | `studies/git25-wave216-landing-1212.md` | `0340e38` | 22:10:53Z | 22:02:14Z | 22:14:49Z | 236 s | 519 s | 755 s | 19:30:16Z |
| 4 | git31 | t_261212204406ee442e | fill3b | `studies/git31-wave222-landing-1212.md` | `6e65602` | 22:10:59Z | 22:02:16Z | 22:14:53Z | 234 s | 523 s | 757 s | 20:44:06Z |
| 5 | git30 | t_261212184922dddc35 | fill7 | `studies/git30-wave212-landing-1212.md` | `f7e9a0f` | 22:11:04Z | 22:02:23Z | 22:14:57Z | 233 s | 521 s | 754 s | 18:49:22Z |
| 6 | git19 | t_2612121933057c15d2 | fill6 | `studies/git19-wave216b-landing-1212.md` | `a117055` | 22:11:08Z | 22:02:44Z | 22:15:01Z | 233 s | 504 s | 737 s | 19:33:05Z |
| 7 | git36 | t_261212195809230e78 | fill4b | `studies/git36-wave218-landing-1212.md` | `190c64a` | 22:11:13Z | 22:03:16Z | 22:15:04Z | 231 s | 477 s | 708 s | 19:58:09Z |
| 8 | git37 | t_26121219581061e07b | fill4b | `studies/git37-wave218-landing-1212.md` | `60b43ae` | 22:11:20Z | 22:03:20Z | 22:15:06Z | 226 s | 480 s | 706 s | 19:58:10Z |
| 9 | git40 | t_26121219581218e68d | fill4b | `studies/git40-wave218-landing-1212.md` | `bbda4ad` | 22:11:31Z | 22:03:24Z | 22:15:09Z | 218 s | 487 s | 705 s | 19:58:12Z |
| 10 | git1 | t_2612121734128bdb7c | fill5b | `studies/git1-wave207-landing-1212.md` | `5ce9b4c` | 22:11:46Z | NIC | NIC | NIC | NIC | NIC | 17:34:12Z |
| 11 | git3 | t_261212173414ba2553 | fill5b | `studies/git3-wave207-landing-1212.md` | `91db2a8` | 22:11:59Z | 22:08:57Z | 22:15:16Z | 197 s | 182 s | 379 s | 17:34:14Z |
| 12 | git32 | t_2612121930202eb6b1 | fill19 | `studies/git32-wave216-landing-1212.md` | `3d33a76` | 22:12:17Z | 22:09:12Z | 22:15:21Z | 184 s | 185 s | 369 s | 19:30:20Z |

Readings (git-measured order; hub and READY seconds brief):

1. **Git order and hub order agree 11/11** on the stated cells (positions
   1-9 and 11-12 map monotonically onto the eleven stated hub flips); each row
   id joins by exactly one commit (`--all --grep` = 1 each), so ordering rests on
   the object graph and the row-id join, never on clock proximity. git1's hub
   second is NIC; by monotonicity it would sit in the 7 s window between git40's
   22:15:09Z and git3's 22:15:16Z — derived, not measured, and not used below.
2. **The pass is READY-FIFO: 55/55 pairs concordant, 0 inversions** between the
   eleven stated SEEN+READY seconds and commit order. Under the same pairs,
   **filing age anti-orders it 43/66** (23/66 concordant): the two oldest-filed
   rows (git1, git3, filed 17:34Z) committed 10th and 11th while the
   youngest-filed (git31, 20:44:06Z) committed 4th. Every prior cut on this seat
   graded this question with claim seconds NIC and reported the same direction
   (wave207: 13/15 filing-age inversions); this drain settles the mechanism, not
   just the direction — the queue key is the READY note.
3. **The band falls 242 s -> 184 s, and the pacing identity explains it.**
   With drain end 22:12:17Z, lag_i = (drain_end - commit_i) + (hub_i -
   drain_end): position 1 = 95 s + 147 s = 242 s; position 12 = 0 s + 184 s.
   The commit span (95 s) exceeds the hub span (37 s), so the later position nets
   LESS. That is the third drain on this seat to bracket the identity from the
   other side: wave207 (64 s commit span vs 10 s hub span) fell 196 s -> 159 s,
   wave218c (2 s vs 3 s) was flat-to-inverted at 130 s -> 131 s, and now 95 s vs
   37 s falls again. **The direction of the band is decided by which span is
   larger; "the first flip pays the largest sweep" is a consequence of large
   commit spans, never a rule.**
4. **The drain is not fill-aligned.** Twelve commits carry eight fills (fill2c,
   fill5b, fill1g, fill19, fill7, fill3b, fill4b, fill6) across twelve seats; the
   "wave231" label names the fill this refill produced, not the drain's
   membership. Three of the twelve rows were filed 17:34Z-18:49Z, i.e. the pass
   re-drained rows up to 4h41m02s old (git3 filed->LANDED 16862 s) beside rows
   whose own filed->commit was only 1h26m53s (git31, 5213 s — the drain's
   shortest). git3, the drain's oldest commit, is one of the two rows whose
   brief records a BURST-404 brief origin (the other is git19, filed 19:33:05Z,
   filed->LANDED 9716 s), which is the honest reading of a 4h41m filed->LANDED:
   a delivery stall ahead of SEEN, not slow work.
5. **Twelve rows, twelve seats, eleven zeroed.** The brief lists eleven seats and
   the probes report OPEN=0 on each; the drain carries a twelfth row (git1) whose
   hub second the brief does not state. Since the brief's zeroed list is per
   seat, the consistent reading is that git1's seat still held another open row
   after this land — an inference from the brief's framing, tier D, and the
   reason the fill filed eleven studies rather than twelve.

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_2612122000539ec22a` returns exactly one commit (this run,
HEAD `d419ab7`); `git show` gives one file,
`studies/git14-wave218c-landing-1212.md` +446/-0, parent `66e15b6`;
`merge-base --is-ancestor 3a08b5a HEAD` exits 0; blob
`d694e0b67a32b4cf93deff8356105ca95cbbacfa` is identical at the landed sha and at
HEAD; the commit subject names seat git14 and the row id. PASS-ID, not
PARTIAL-NOTE, and the mirror-lag ceiling is the tightest this seat has recorded:
the commit was already in the clone by the HEAD committer freeze (22:26:07Z),
bounding mirror lag at <= 925 s.

F2. **The chain is complete — the first closure on this seat in five cuts.**
Filed 20:00:53Z (D); pulse flip to todo 21:17:02Z (B); SEEN+READY 21:56:24Z (B)
with branch and sha inside the landed blob; landed commit 22:10:42Z (M); LANDED
note 22:14:44Z (B). The four cuts before this one each carried at least one hub
second as NIC and each closed its subject's READY->LANDED as a bound
([130 s, 8577 s] in wave218c, [159 s, 13247 s] in wave207). The one leg still
not separately pinned is inside the flip: the brief states one combined
`SEEN+READY` second, so the SEEN's own second is B-combined, not measured. The
READY-named pre-squash sha `e70289f4…` stays NIC (`git cat-file -t` fatal), so
the READY's document form is all the clone pins — exactly the E5 shape the last
cut named.

F3. **READY->LANDED is a measured 1100 s, and the sweep is 22% of it.**
858 s READY->commit + 242 s commit->LANDED note = 1100 s, with no interior NIC
leg. The 858 s is lander-side: the subject READY'd first of the twelve
(21:56:24Z, before every other stated second) and its commit is drain position
1, so nothing in the drain was ahead of it — the wait is queue + apply, not a
squad-mate. Any latency budget built on commit->note understates this row's wait
by 4.5x, and the same shape holds across the eleven: READY->LANDED runs
[369 s, 1100 s], median 737 s, mean 732.4 s (n=11, all pairs of stated
seconds). The sweep term itself runs only [184 s, 242 s].

F4. **First-try for the whole cohort, evidenced — not asserted.** One mainline
commit per row id for all twelve rows (`--all --grep` = 1 each, M); one file per
commit, no second commit for any row id, no FIX exit named for any of the eleven
seats in this brief (B negative); the subject's in-blob row note records the
suite green at landing (`5093 passed, 4 skipped, 312 xfailed`, exit 0) and the
identical counts reproduce at this clone's HEAD this run, so the landing-time
pass line is corroborated by a separate run rather than recalled. A BURST-404
brief origin (git3, git19 in the brief's own notes) is a delivery fault ahead of
SEEN, not a code FIX round, and is graded as a pre-SEEN leg, not a FIX round.

F5. **The pass is READY-FIFO; filing age is the wrong key.** 55/55 concordant
pairs between READY order and commit order, 0 inversions; filing age gives 23/66.
Two consequences the fleet can act on: (a) a row's drain position is decided the
moment its READY note lands, so "re-file to jump the queue" has no path — the
oldest rows here waited 4h41m and still landed last; (b) a lead reading drain
order as cohort order (the wave207 reading, 6/6 by cohort, 13/15 anti-ordered by
filing age) was reading a proxy; the queue key is the READY note and it is now
stated, so the proxy is not needed.

F6. **READYing first tripled the wait, and the last rows landed fastest.** The
two rows that READY'd last (git3 at 22:08:57Z, git32 at 22:09:12Z) have the
shortest READY->LANDED in the drain (379 s, 369 s) and the shortest sweep
(197 s, 184 s); the two that READY'd first (git14, git13) have the longest
(1100 s, 1086 s). Fitting the eleven stated pairs, READY->commit falls by 673 s
across a 768 s spread of READY times (least-squares slope -0.88, intercept
849.7 s at the first-READY origin; residuals [-24 s, +60 s], the +60 s outlier
being git40, whose commit sits 11 s after git37's — the largest gap among the
drain's first nine positions). Read the other way round, all twelve commits of
the drain fall 858 s-967 s after the first READY note of the pass (a 109 s
window), so a row's
READY->commit is essentially the pass cadence minus how late it READY'd. Both
edges are caveated: a slope of -0.88 rather than -1 means the pass start is a
window, not a knife-edge, and a row that misses a pass entirely waits for the
next one, so the rule is about position within a pass, never an argument to
delay work.

F7. **Two OPEN=0 probes, one of them before the wave it reports.** The brief
states both probe seconds: 22:14:18Z is **26 s before** the earliest stated hub
flip (22:14:44Z), so it cannot be the observation probe for this wave's eleven
flips; 22:16:43Z is 82 s after the last flip (22:15:21Z) and is the probe
consistent with observing all of them. Seat-zeroing itself stays per-seat
(OPEN=0 per seat, the brief's framing): a twelve-commit drain left the brief's
zeroed list at eleven, which is only consistent if one of its twelve seats held
another open row. A leader quoting the earlier probe as this wave's evidence
would be citing a probe that precedes its own datum.

F8. **Other open rows at freeze, cited honestly.** The BURST rows still claimed
on 404-mirror with fill10/fill3d/fill13 briefs (awaiting BRIEF-MIRROR or a
leader slice), git26's fill7 row on a BURST rc0 stall-cut at 22:06:50Z staying
open for the lead, scoped landed >=997 (cycle231) and the fill's stated open
>=50 / every-seat >=1 restore target are brief tier B at the 22:16:43Z probe and
are not re-measured here. This row's own brief is readable, so no BRIEF-MIRROR
wait applies to this seat.

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing, and make the READY second
   an exported field.** READY note time, branch sha, landed sha + committer
   clock, LANDED note time, drain position and artefact kind, per row, in the
   landing pass snapshot loop (`superleader/landing_process.py` `process_queue`
   def :973, snapshot order :987-; per-row `RowResult` :347-366 carries
   row/branch/sha but no timestamp, re-read at HEAD `d419ab7` this run) with a
   test asserting the fields are emitted per row (red first, then green). This
   is this seat's rule 1 for the **fifth** consecutive cut (wave174 lines
   306-317, wave186 lines 372-384, wave207 lines 315-330, wave218c lines
   319-330, now), and the cost datum finally moves: this cycle's brief carried
   hub note seconds and every leg above became arithmetic, so the rule's payoff
   is no longer hypothetical — but it arrived through the leader's brief, not
   through the landing pass, so a drain whose brief omits a second is still a
   bound, and the READY second is still only combined with SEEN.
2. **Order and read a drain by the READY note, never by filing age, and publish
   position plus both spans beside any offset.** This drain: READY-FIFO 55/55,
   filing-age 23/66, band 242 s -> 184 s fully explained by the 95 s commit span
   against the 37 s hub span. With the READY second exported (rule 1) both
   readings become readouts; without it, the queue key has to be reconstructed
   from a brief, which is what this study did.
3. **Budget READY->LANDED from the queue term, not the sweep.** Measured across
   the eleven: queue term [182 s, 858 s], sweep [184 s, 242 s], total
   [369 s, 1100 s]. The sweep is roughly a fifth of the total and it shrinks
   with drain position, so a pass-level SLA built on commit->note is wrong by
   4.5x on the first row and by 2x on the last.
4. **Treat a READY row as queued, not as done, and do not rank a row by its
   queue position.** In this drain the first-READY row paid 1100 s and the
   last-READY rows paid 369 s for identical work kinds (all twelve rows are
   studies, +244 to +669 lines each, all first-try); within a pass, READY order
   and total latency are anti-correlated. Across passes the ordering reverses,
   so no seat-level lag ranking survives — same finding as wave218c F5, now with
   a measured queue term behind it.
5. **Verify the landed sha five ways before any chain cell is written** —
   `--grep` count, stat, ancestor, blob equality, parent — as done here for
   `3a08b5a` (F1). The READY-named pre-squash sha stays NIC (cat-file fatal), so
   first-try rests on the one-commit count plus the in-blob suite line, both
   named (F4).

**Winner: rule 1, executed first** — every other finding here is downstream of
the note export. With the READY second and the LANDED second emitted per row at
landing, rules 2-4 become readouts instead of replays: the queue key is a
column, the band is arithmetic from two exported spans, and the next cycle's
brief-borrowing that has now closed this seat's chain for five cycles running
stops being the only route to a chain.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill11 brief `t_2612122219286877cc` (git14 allocation: subject row `t_2612122000539ec22a` done 2026-12-12T22:14:44Z; pulse flip to todo 21:17:02Z; SEEN+READY in todo 21:56:24Z; hub done window 22:14:44Z-22:15:21Z over the eleven seats with each seat's own done second and SEEN+READY second; leader probes 22:14:18Z and 22:16:43Z OPEN=0 each; git36 named as the longest silent-todo recovery; BURST 404-mirror claimed rows with fill10/fill3d/fill13 briefs; git26 fill7 BURST rc0 stall-cut 22:06:50Z; scoped landed >=997, cycle231; restore target open >=50 / every-seat >=1) | 2026-12-12 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `d419ab7` (committer 2026-12-12T22:26:07Z), audit freeze 23:06Z: five-way identity of `3a08b5a`, blob equality `d694e0b`, parent `66e15b6`, the twelve-commit first-parent cohort table, `--all --grep` hit counts (1 per row id), `cat-file` absence of `e70289f4…`, row-id decodes, `git log --all -- studies/git14-wave231-landing-1212.md` = 0 lines, `ls studies \| grep -c wave231` = 0, UTC arithmetic | 2026-12-12 | measured (within 60d) |
| S3 | Subject's landed file `studies/git14-wave218c-landing-1212.md` (commit `3a08b5a`, committer 2026-12-12T22:10:42Z, +446/-0): 5-part FIRST-GO note (lines 60-114), evidence table (lines 165-183), legs (lines 190-209), cohort (lines 211-244), findings F1-F7 (lines 246-315), ranked conclusion (lines 317-357), READY note (lines 425-446) with in-blob branch `burst/t_2612122000539ec22a`, evidence sha `e70289f4…` and the in-blob suite line | 2026-12-12 | tool (within 60d) |
| S4 | This seat's prior cuts: `studies/git14-wave207-landing-1212.md` (position 5/6, 159 s, [159 s, 13247 s] bound, 13/15 filing-age inversions, rule 1 lines 315-330), `studies/git14-wave186-landing-1212.md` (197 s at position 12/19, rule 1 lines 372-384), `studies/git14-wave174-landing-1212.md` (flat band 149-155 s, n=16, rule 1 lines 306-317) | 2026-12-12 | tool (within 60d) |
| S5 | Cohort sibling studies read at their landed blobs this run (one commit per row id, sizes +244 to +669 lines): `studies/git13-wave220-landing-1212.md`, `studies/git25-wave216-landing-1212.md`, `studies/git31-wave222-landing-1212.md`, `studies/git30-wave212-landing-1212.md`, `studies/git19-wave216b-landing-1212.md`, `studies/git36-wave218-landing-1212.md`, `studies/git37-wave218-landing-1212.md`, `studies/git40-wave218-landing-1212.md`, `studies/git3-wave207-landing-1212.md`, `studies/git32-wave216-landing-1212.md`, `studies/git1-wave207-landing-1212.md` | 2026-12-12 | tool (within 60d) |
| S6 | `tests/test_fill23_claim_to_land_1210.py` (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method and the claim->READY->commit->LANDED leg taxonomy this study's legs follow | 2026-12-12 | method (within 2y) |
| S7 | `burst/supervisor.py:102-106` and `.gitignore:7-8` (read at HEAD this run): `notes_of` drops note `at`, and the local board path is gitignored, so hub note seconds are tier B via the brief and never re-measured in this clone | 2026-12-12 | tool (within 60d) |
| S8 | `superleader/landing_process.py:347-366, 973, 987` and `superleader/land_gate.py` (read at HEAD `d419ab7` this run): the landing pass whose `RowResult` carries row/branch/sha but no timestamp, which rule 1 extends | 2026-12-12 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py` (read at HEAD this run): the 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-12 | tool (within 60d) |
| S10 | Baseline full-suite run at HEAD `d419ab7` before any edit this row made: `5093 passed, 4 skipped, 312 xfailed` (exit 0) — identical counts to the subject's own in-blob landing-time line (S3), corroborating it from a separate run | 2026-12-12 | measured (within 60d) |
| S11 | This worktree's pre-existing unstaged `opencode.json` harness edit (provider/model seat configuration, observed at claim time): never staged by this row, per this seat's standing CHECK note | 2026-12-12 | tool (within 60d) |

Eleven dated sources; tool sources S2-S3, S5, S7-S11 are within 60 days of
2026-12-12, method source S6 within 2 years. Hub note seconds (pulse flip,
SEEN+READY, LANDED, probes) are brief tier B (S1); nothing hub-side was
re-measured in this clone and no number above rests on an invented timestamp.

## Risks

- Every hub second in this study is brief tier B; the 1100 s is arithmetic on
  two stated seconds, not a replay. If a hub export disagrees with the 22:14:44Z
  flip or the 21:56:24Z READY, F3 and rule 3 must be re-issued, not patched.
- The subject SEEN second is combined with READY, so the 2362 s pulse->READY leg
  is a combined-flip interval, not a measured work time.
- n=12 commits, n=11 stated pairs. The READY-FIFO reading (55/55) rests on
  eleven READY seconds from one brief; the -0.88 slope and its [-24 s, +60 s]
  residuals are a fit over eleven points, and the 858 s-967 s commit window is
  derived from the same eleven pairs; all are reported as such, and the "within
  one pass" caveat in F6 is load-bearing, not decoration.
- git1's hub second is NIC, so the twelve-commit cohort has eleven hub cells;
  the inferred 7 s window for its flip is derived, unused below, and marked.
- The band direction rests on the pacing identity, which is arithmetic under
  order-preserving clocks; it is not a replay of the lander's internals, and the
  queue-term model in F6 is a fit to stated seconds, not a reading of the
  lander's queue file (that file is hub-side and absent here).
- Other-open-row states (BURST 404-mirror claims, git26's rc0 stall-cut, scoped
  landed >=997, open >=50 target) are brief tier B at the 22:16:43Z probe; the
  git-visible drain is the only later work this audit read.

## FILES

studies/git14-wave231-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave231-landing-1212.md`
  — red first (exit 2, no file), green count carried on the READY note below
  (floor >= 5); the count includes the freshness summary line the READY note
  carries, so it is re-measured after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git14-wave231-landing-1212.md`
  — exit 0, summary carried on the READY note (pasting it here would add dated
  lines and inflate the brief grep count, per this seat's standing CHECK note,
  `studies/git14-wave218c-landing-1212.md:413-416`).
- Full suite: `python3 -m pytest -q` — last line carried on the READY note. The
  count is invariant to this file: the baseline run at this clone's HEAD before
  this row's first edit and every run after it return identical counts
  (`5093 passed, 4 skipped, 312 xfailed`; durations run-variable), so no test's
  result depends on this file's content, and re-stating the READY line does not
  move it.
- `git status --porcelain` — shows only the pre-existing unstaged harness
  `opencode.json` edit, which is not this row's; every commit this row made
  touches this one studies file only (`git show --stat`, per commit).

## READY

READY: branch `burst/t_2612122219286877cc`; evidence commit: the first commit
that adds this file — its sha is recorded on the line below after the commit,
and on the row note (the supervisor pushes). One new file:
`studies/git14-wave231-landing-1212.md`.

- Evidence commit: `bec4e57023ab0e9c97ce8fa566e9c1fa60873b4f` (first commit
  adding this file; the final commit re-states this READY line only)

CHECK output (measured 2026-12-12, re-run after this restatement): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave231-landing-1212.md`
= 32 (exit 0, floor >= 5, re-measured after this restatement); freshness
`python3 tools/study_freshness_check.py studies/git14-wave231-landing-1212.md`
= exit 0, `dated=15 oldest=2026-12-12 reference=2026-12-12`; full suite
`python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed` (exit
0). Durations are run-variable across every run of this row and the checker's
independent runs (`96.81s` baseline before this row's first edit, then
`86.13s`, `85.11s`, `89.65s` for this row and `93.31s`, `86.94s` for the
checker) while the counts are identical on all of them and match the subject's
own in-blob landing-time line. `git status --porcelain` then shows only the
pre-existing unstaged harness `opencode.json` edit, never staged by this row;
every commit this row made touches this one studies file only.