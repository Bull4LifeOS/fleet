# git30 wave256 landing 2026-12-13: git30's fill22 row t_261213023640935da3 lands 8th of 22 with READY->LANDED 2140 s tied-5th-longest of the 20 stated READYs — READY-FIFO 189/0/1-tie while filing age is near-chance 126/105 over 231 pairs, 90.1% of its wait is READY->squash queue, and its refill still filed 483 s after the flip

Slug: `git30-wave256-landing-1212` · Study date: 2026-12-13 · Seat: git30 ·
Subject row: `t_261213023640935da3` (SL-GOAL fill22, cycle251 replacements —
this seat's own just-landed row, hub done 2026-12-13T03:49:11Z, **8th of
22 relayed flips** of the wave256 sweep) · This row:
`t_261213035714572102` (SL-GOAL fill22b, cycle256 replacements, filed
2026-12-13T03:57:14Z decoded).

FILES: studies/git30-wave256-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git30-wave256-landing-1212.md` was absent in this worktree
  (brief CHECK red first, exit 2, 2026-12-13T04:03:25Z, below) and
  `git log --all --oneline -- studies/git30-wave256-landing-1212.md`
  returned 0 lines this run, so no sibling row landed this file first.
  Each of the 22 fill22b seats keeps its own slug, so no collision and
  this seat does not stand down.
- The subject row's landing is clean: exactly one B4L-Fleet squash
  subject names its row id in the clone (`3a6e73d`, this run), one
  file, and this brief names no FIX round for this seat. The subject's
  own landed artefact `studies/git30-wave251-landing-1212.md` is
  readable in the clone and carries its row note with branch
  `burst/t_261213023640935da3`
  (in-blob, `studies/git30-wave251-landing-1212.md:477-484`), so no
  brief-not-readable / BRIEF-MIRROR wait applies to this seat; the
  brief's BURST 404 mirror remainder is other rows, cited and not
  re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is
  harness seat configuration (provider/model written by this seat's
  environment before this row's first edit), never staged by this row
  — the same edit recorded in-tree by this seat's prior cuts
  (`studies/git30-wave251-landing-1212.md:30-34`).

Brief CHECK red first (2026-12-13T04:03:25Z, before this write):
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave256-landing-1212.md` exits 2 (no such file). The
measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Wave256 sweep, git clock for the 22 relayed seats (tier M, this run):
  squashes 2026-12-13T03:41:50Z-2026-12-13T03:46:56Z (306 s span),
  sorted order git26 `6d0fb38` first to git4 `c4dedcc` last; the
  subject's parent is `42f1044` (git49, relayed position 7). The 2
  seats whose READY second this brief does not state (git4; git37,
  SEEN-only stated) still carry git-order positions here, so every git
  statistic below is over all 22, and every hub READY statistic is
  over the 20 stated, stated as such. Interleaved non-wave256 squash
  commits sit between some of these on main (e.g. git3 `8d0f0f3`
  between git49 and git36 in the parent chain), so the 22 are an
  order, not claimed as one contiguous segment.
- Wave256 sweep, hub clock (tier B, this brief): hub done
  03:48:50Z-03:50:09Z window, twenty-two seats, git26 first at
  03:48:52Z and git4 last at 03:50:09Z; the subject is the 8th flip.
  (The brief's window opens 03:48:50Z; the earliest stated per-seat
  done second in its allocation list is git26 03:48:52Z, 77 s hub span
  over the 22 stated seconds.)
- Leader recount after the wave (tier B): probes 03:51:09Z and
  03:54:02Z, OPEN=0 on each of the twenty-two seats, identical
  zero-set. Both probes postdate every relayed flip (probe 1 is 118 s
  after the subject flip, probe 2 is 291 s after it).
- Clone HEAD freeze: `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`,
  committer 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z (git,
  tier M); every M cell below was read at that HEAD. Audit freeze
  2026-12-13T04:03:25Z (`date -u`, this run, at this file's red CHECK;
  the first write follows within minutes).
- My own row filed 2026-12-13T03:57:14Z (row-id decode, tier D) —
  483 s after the subject flip and 192 s after the second probe,
  which is why this study exists.
- Everything below is true only at its stated freeze. The brief's
  other open-row context (READY remainder pending lander: 7 claimed
  READY git1/git2x3/git3/git5/git8 at last scan, plus fill23
  mirror-only claimed awaiting seat runs; scoped landed >=1192,
  cycle256; the fill's stated restore target open >=50 and every-seat
  >=1) is brief tier B at the 03:54:02Z probe, quoted and not
  re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`, this checkout) names
`tools/test_study_door.py` as this note's check; that path does not
exist here (`ls tools/` returns only `study_freshness_check.py`, this
run; `ls tools/test_study_door.py tests/test_study_door.py` both
fail), so per in-tree precedent
(`studies/git30-wave251-landing-1212.md:76-82`) the note ships inside
the deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill22b git30 allocation: audit this seat's own
  just-landed row `t_261213023640935da3` (hub done
  2026-12-13T03:49:11Z, SEEN+READY 03:13:31Z) from hub row/note
  evidence to dated sources plus one ranked conclusion: its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try vs FIX-rounds, then >=5 dated sources and a
  ranked fleet lesson (first = do first). One new file, this slug;
  nothing else changes. Stand down if the same file landed first from
  another row.
- **BEST:** Extend, do not rebuild. The subject's own landed artefact
  `studies/git30-wave251-landing-1212.md` (squash `3a6e73d`, this
  sweep) already fixed this seat's tier labels, evidence-table,
  two-clocks and leg forms — and closed its own subject chain at a
  measured READY->LANDED 1024 s from brief-stated seconds
  (`studies/git30-wave251-landing-1212.md:224-233`). What is new here
  and measurable nowhere earlier for this seat: the subject is that
  wave251 study row itself, landed **8th of 22** in both clocks with
  its READY second 2 s behind a tied pair (git36/git49 both
  03:13:29Z), the wave's READY-FIFO perfect over the 20 stated READYs
  (189/0/1-tie) while filing age stays near chance (126/105), the
  squash->LANDED lag falling 422 s -> ~192 s then plateauing (not
  monotonic this wave), and — unlike the two prior cuts — the builder
  branch tip preserved remotely with a blob byte-identical to the
  squash. No new tool; the cohort table below is this seat's existing
  house form, one wave wider.
- **DATA:** Measured this run at HEAD `1d13db1` (committer
  2026-12-13T03:59:20Z). Subject squash
  `3a6e73d0ba901e6d836abea9a765380ef1bc27cc` (committer
  2026-12-13T03:45:39Z), parent `42f1044` (git49), one file
  `studies/git30-wave251-landing-1212.md` +498/-0, blob
  `8c92b7e2b195368d0791e31676b442832788a427` identical at the squash,
  at the builder tip `55d70e5`, and at HEAD, ancestor of HEAD (exit
  0), exactly one B4L-Fleet squash per relayed row id (22/22 this
  run). Two builder commits name the row id, both before the hub
  READY second: evidence `cc8495f` 2026-12-13T03:05:24Z (+487/-0)
  and READY-restate `55d70e5` 2026-12-13T03:11:03Z (+17/-6), the
  second 148 s before the brief's READY second 03:13:31Z. Row-id
  decodes verified 22/22 this run: first 12 digits as YYMMDDHHMMSS
  UTC (method `tests/test_fill23_claim_to_land_1210.py:147`, decode
  validated 2026-12-10). Hub seconds come from this brief only — the
  board is hub-side, and in-tree `notes_of` drops note `at`
  (`burst/supervisor.py:102-106`, still true at HEAD read this run) —
  so every hub second is tier B, never re-measured here.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the
  subject's identity five ways — done in DATA; (3) build the 22-row
  relayed cohort table (landing order, filed decodes, hub seconds,
  git squashes) from one measured script, with the 2 READY-NIC seats
  named, not filled in; (4) grade the subject's chain per leg with a
  tier per cell; (5) compute the legs and cohort statistics
  (READY-order concordance, filing-age concordance, spans, lag
  series, READY->LANDED distribution) with stdlib `datetime` on
  labelled inputs; (6) findings F1-F8, ranked conclusion re-checking
  the wave251 winners, sources, then CHECK + freshness + full suite;
  (7) reader + checker sub-agents for the read-back and the run, per
  this row's working rules.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave256-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain
  tabulated with a tier per cell, LANDED second 03:49:11Z (B) with the
  landing squash identified five ways (M); READY->LANDED stated as the
  measured 2140 s (B,B) with its 1928 s READY->squash term; cohort
  table 22 relayed rows (20 stated READYs + 2 named NIC), with both
  spans and the lag series; >=5 dated sources inside thresholds
  (freshness exit 0); ranked conclusion winner first; every commit
  this row made touches this one studies file only (`git show
  --stat` per commit), and `git status --porcelain` before commit
  shows only this file added plus the pre-existing unstaged harness
  `opencode.json` edit; full suite green with its count on the READY
  note.

## Question

The subject row is this seat's own fill22 row — the wave251 study
itself — SEEN+READY at 2026-12-13T03:13:31Z (brief) and flipped done
at 2026-12-13T03:49:11Z (brief) as the 8th of 22 relayed flips of a
sweep whose git clock ran 03:41:50Z-03:46:56Z and whose hub clock ran
03:48:52Z-03:50:09Z. What is its true note chain, what is its honest
READY->LANDED, was it first-try, and what does an early-drain landing
whose builder tip survives remotely say about ordering a landing pass
and about quoting a row's wait?

Answer, up front: the landing is on main and verified five ways (F1);
the chain is complete on the hub seconds the brief states — filed
2026-12-13T02:36:40Z, SEEN+READY 03:13:31Z, squash 03:45:39Z, LANDED
03:49:11Z — with only the claim/pulse split and the SEEN's own second
inside the combined note unpinned (F2); **READY->LANDED is a measured
2140 s (35m40s), tied-5th-longest of the 20 stated values**, and
1928 s of it is READY->squash queue wait against a 212 s sweep lag,
so quoting commit->note as the latency understates this row's wait
10.1x (F3); the row is **first-try** on the git evidence — one
squash, one file, two pre-READY builder commits (evidence + READY
restate, the house pattern), no FIX leg named for this seat (F4);
**the pass is READY-FIFO, 189 pairs concordant, 0 discordant, 1 tied
READY second (git36/git49 at 03:13:29Z, 2 s ahead of this subject),
while filing age is near chance at 126/105 over 231 pairs** — the
subject's landing position was set by its READY second, not its
filing (F5); and the subject's filed->LANDED total of 4351 s pools a
2211 s pre-READY leg (50.8%) with the 2140 s landing leg, so any wait
ranking that pools filed->LANDED still misranks this row (F6). The
refill leg is 483 s after the flip (192 s after the second probe,
which already read OPEN=0), so filing the next row from the LANDED
event — not the probe pair — remains this wave's first lesson (F7,
ranked conclusion).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured: commit objects read this
run at HEAD `1d13db1`, clone freeze 2026-12-13T03:59:20Z), **B**
(brief-relayed: this row's fill22b brief; the hub board is not in this
clone), **D** (derived: row-id first 12 digits as YYMMDDHHMMSS UTC,
method `tests/test_fill23_claim_to_land_1210.py:147`, or stdlib
`datetime` subtraction on labelled inputs), **B-text** (quoted by a
file inside this clone) or **NIC** (searched for, not found; never
interpolated). Two clocks are kept apart throughout: `commit_at`
(committer UTC, M) and `note_at` (hub note, B). Landing equivalence
is tested five ways: subject-naming squash count, `git show` stat,
`merge-base --is-ancestor`, blob hash at the squash vs at HEAD, and
parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261213023640935da3` (id digits `261213023640`) | 2026-12-13T02:36:40Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py:147`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / pulse flip to todo | second not stated in this brief for this seat | NIC (brief) / B absence | Nothing alone — the filed->READY leg below cannot be split into claim wait vs seat work | Whether the row sat in todo, was claimed, or waited on a mirror before SEEN |
| 3 | SEEN note | not separated from READY in this brief; the brief states one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 03:13:31Z | The SEEN's own second, or the exact pytest line it carried (see row 12) |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git30-wave251-landing-1212.md:74-148`) | B-text (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the kit's named door test ran — `tools/test_study_door.py` is absent in this checkout |
| 5 | READY note (at/by/sha) | **at 2026-12-13T03:13:31Z** (B, 7th in READY order of the 20 stated, 2 s behind the git36/git49 tied pair); by the git30 seat; branch `burst/t_261213023640935da3`, evidence sha `cc8495f963fc71b0338cbb63b1040cf673687f38` recorded in-blob (`studies/git30-wave251-landing-1212.md:482-484`) and resolvable in this clone (M, this run); builder READY-restate commit `55d70e5` at 2026-12-13T03:11:03Z precedes the hub second by 148 s (D) | B (at) / B-text (document) / M (shas) | The row self-flagged READY with a named branch and a resolvable evidence sha, 1928 s before its landed squash | The hub note's own text, or which second inside 03:11:03Z-03:13:31Z the note was posted |
| 6 | FIX round(s) after READY (K05) | none named in this brief for this row; no FIX-subject commit names this row id in the clone (grep this run = 0); both builder commits predate the hub READY second | B negative / M negative | No hold condition fired for this row at the audit freeze; the second builder commit is the pre-READY evidence restate, not a post-READY FIX | A first-try PASS by itself — see F4 for the full evidence set |
| 7 | Landed squash naming seat git30 + row id | **`3a6e73d0ba901e6d836abea9a765380ef1bc27cc`**, exactly one B4L-Fleet squash, committer 2026-12-13T03:45:39Z, parent `42f1044` (git49, relayed position 7), relayed position 8 of 22, one file `studies/git30-wave251-landing-1212.md` +498/-0 | M | This sweep's landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `8c92b7e2b195368d0791e31676b442832788a427` identical at `3a6e73d:studies/git30-wave251-landing-1212.md`, at builder tip `55d70e5:`, and at `HEAD:`; ancestor of HEAD (exit 0); remote ref `origin/burst/t_261213023640935da3` still points at `55d70e5` (M, this run) | M | The study at HEAD is byte-for-byte the builder's final tip — PASS-ID, not PARTIAL-NOTE, and builder==squash content is verifiable this wave | That the remote ref will survive later pruning |
| 9 | Pre-land seat branch | branch `burst/t_261213023640935da3` present as remote-tracking ref at `55d70e5` (M, this run); no local branch | M | The seat branch tip that fed the squash is pinned in the clone, unlike the two prior cuts where it was gone | The branch's later fate hub-side |
| 10 | Hub LANDED flip | 2026-12-13T03:49:11Z — **8th of 22 relayed flips** of the sweep (git26 first 03:48:52Z) | B (brief) | Position on the hub clock; commit->note 212 s (D, F3) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing squash is `3a6e73d` | NIC (note) / M (identified squash) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed in 175.59s` (exit 0), recorded in the landed file's own READY section (`studies/git30-wave251-landing-1212.md:492-495`) | B-text (in blob) | The row landed green; pre-land FIX rounds would have shown as a hold — none exist | A count at an arbitrary later commit (later HEADs are re-measured on this row's READY note) |
| 13 | Leader OPEN=0 probes | 03:51:09Z (+118 s after the subject flip) and 03:54:02Z (+291 s), identical zero-set over the 22 seats | B | The seat was zeroed by this wave, hence this fill22b study exists; both probes postdate every relayed flip | The probes' scope beyond the 22 relayed seats, or any claim/READY second beyond row 5 |
| 14 | Audit freeze for this study | HEAD `1d13db1` committer 2026-12-13T03:59:20Z; audit freeze 2026-12-13T04:03:25Z | M | The state every M cell above was read at | Any hub-side state after 03:49:11Z |

Read strictly: rows 7-9 are the strongest facts (M). Row 5's READY
second is tier B, so 2140 s is a **measured** span on two stated
seconds, not a replay — and both seconds are the brief's, which is
exactly the datum the standing rule asked to be exported at landing.
Hub note text is NIC throughout; nothing hub-side was re-measured in
this clone.

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 5) | 2211 s (36m51s) | D -> hub note (B) | D; unsplittable (row 2) — claim wait, brief read and seat work pooled; builder commits sit inside it at +1724 s (evidence) and +2063 s (READY restate) |
| READY -> landed squash (5 -> 7) | **1928 s (32m08s)** | hub note (B) -> committer (M) | D; pure lander-side queue + apply wait; the subject READY'd 7th and squashed 8th |
| landed squash -> LANDED note (7 -> 10) | **212 s (3m32s)** | committer (M) -> hub note (B) | D; the sweep lag for relayed position 8 of 22, inside the wave's 422 s -> ~192 s fall-then-plateau (F5) |
| **READY -> LANDED (total, 5 -> 10)** | **2140 s (35m40s)** | hub note (B) -> hub note (B) | **measured** — tied-5th-longest of the 20 stated values [1637 s, 2153 s], median 2129.5 s; no interior NIC leg, because this brief states both seconds (subject only) |
| filed -> LANDED note | 4351 s (72m31s) | D -> hub note (B) | D; a total, not a work time — 50.8% of it is the pre-READY leg |
| filed -> landed squash | 4139 s (68m59s) | D -> committer (M) | D |

## Cohort — all 22 relayed seats (landing order; git order = hub order)

Squash shas/stamps are tier M (this run); filed is tier D (decode,
verified 22/22); READY and done are tier B (this brief). READY->LANDED
is tier D on (B,B) inputs where stated, NIC for the 2 seats whose
READY second this brief does not state (git37 states a SEEN second
03:13:18Z only; git4 states neither).

| Pos | Seat | Row | Filed (D) | SEEN+READY (B) | Squash (M, UTC) | Done (B) | READY->LANDED |
|---|---|---|---|---|---|---|---|
| 1 | git26 | `t_26121302363561f1b6` | 02:36:35 | 03:12:59 | `6d0fb38` 03:41:50 | 03:48:52 | 2153 s |
| 2 | git21 | `t_26121302362995f3c4` | 02:36:29 | 03:13:07 | `e0b56c2` 03:42:18 | 03:48:54 | 2147 s |
| 3 | git23 | `t_2612130236322baf43` | 02:36:32 | 03:13:11 | `104e79c` 03:42:40 | 03:48:57 | 2146 s |
| 4 | git37 | `t_26121302523735ff0f` | 02:52:37 | NIC (SEEN 03:13:18) | `fc75803` 03:43:03 | 03:49:00 | NIC |
| 5 | git18 | `t_261213023624d07444` | 02:36:24 | 03:13:21 | `ffa2d2e` 03:44:11 | 03:49:02 | 2141 s |
| 6 | git36 | `t_261213025235a2ebb0` | 02:52:35 | 03:13:29 | `d5f850c` 03:44:35 | 03:49:04 | 2135 s |
| 7 | git49 | `t_26121302364470b6be` | 02:36:44 | 03:13:29 | `42f1044` 03:45:20 | 03:49:09 | 2140 s |
| 8 | **git30** | **`t_261213023640935da3`** | **02:36:40** | **03:13:31** | **`3a6e73d` 03:45:39** | **03:49:11** | **2140 s** |
| 9 | git31 | `t_26121302523165c897` | 02:52:31 | 03:13:44 | `86cff6c` 03:45:53 | 03:49:13 | 2129 s |
| 10 | git39 | `t_2612130252406aa782` | 02:52:40 | 03:13:47 | `ab08292` 03:46:02 | 03:49:18 | 2131 s |
| 11 | git41 | `t_26121302524357d880` | 02:52:43 | 03:13:49 | `47a08d8` 03:46:10 | 03:49:23 | 2134 s |
| 12 | git24 | `t_261213023634efe8a3` | 02:36:34 | 03:14:04 | `7728e49` 03:46:18 | 03:49:30 | 2126 s |
| 13 | git48 | `t_261213025253b310fa` | 02:52:53 | 03:14:05 | `3c6f9f4` 03:46:23 | 03:49:35 | 2130 s |
| 14 | git43 | `t_261213025245938eb0` | 02:52:45 | 03:14:57 | `aaabd3f` 03:46:27 | 03:49:38 | 2081 s |
| 15 | git25 | `t_261213022409251381` | 02:24:09 | 03:15:06 | `72991bd` 03:46:32 | 03:49:41 | 2075 s |
| 16 | git28 | `t_26121302363768d33d` | 02:36:37 | 03:15:25 | `21480f4` 03:46:35 | 03:49:46 | 2061 s |
| 17 | git34 | `t_261213025234bef7b2` | 02:52:34 | 03:16:49 | `6cdef9b` 03:46:37 | 03:49:49 | 1980 s |
| 18 | git44 | `t_261213025247e1fada` | 02:52:47 | 03:19:02 | `f1fac98` 03:46:40 | 03:49:51 | 1849 s |
| 19 | git22 | `t_2612130236304f10c9` | 02:36:30 | 03:19:35 | `d0a3d95` 03:46:42 | 03:49:54 | 1819 s |
| 20 | git7 | `t_2612130210274fc7e0` | 02:10:27 | 03:20:59 | `8a83fa5` 03:46:47 | 03:49:58 | 1739 s |
| 21 | git11 | `t_2612130236131adfce` | 02:36:13 | 03:22:49 | `4697ed7` 03:46:52 | 03:50:06 | 1637 s |
| 22 | git4 | `t_2612130316211fa328` | 03:16:21 | NIC | `c4dedcc` 03:46:56 | 03:50:09 | NIC |

All times 2026-12-13 UTC. Cohort statistics (computed this run,
stdlib `datetime` on the labelled inputs above):

- Git order = hub order over all 22; READY order = both over the 20
  stated READYs, with the 2 READY-NIC seats (git37/git4) interleaved
  at positions 4/22 consistently in both clocks (git37's stated SEEN
  second 03:13:18Z also falls exactly at its position-4 slot, between
  git23 03:13:11Z and git18 03:13:21Z — consistent, but a SEEN second
  is not a READY second and is not counted as one). No order inversion
  anywhere in the measurable cohort.
- READY-FIFO: 189 concordant, 0 discordant, 1 tied pair (git36/git49,
  both READY 03:13:29Z; git36 squashes 45 s and flips 5 s ahead) over
  190 pairs of the 20 stated READYs.
- Filing-age vs landing order: 126 concordant, 105 discordant, 0 tied
  over all 231 pairs of 22 — near chance (expectation 115.5). The
  wave251 filing cluster (16 seats in 28 s) does not repeat: filings
  here spread 02:10:27Z-03:16:21Z, yet order still does not follow
  them (git25 filed 02:24:09Z lands 15th; git11 filed 02:36:13Z lands
  21st; git4 filed last lands last only by READY position, not by any
  filing rule).
- Spans: git 306 s, hub 77 s. Squash->LANDED lag by position:
  422, 396, 377, 357, 291, 269, 229, **212 (subject)**, 200, 196, 193,
  192, 192, 191, 189, 191, 192, 191, 192, 191, 194, 193 s. The lag
  falls steeply for the first 13 positions then plateaus at
  189-194 s — **not monotonic this wave**, unlike wave251's clean fall.
  Endpoint identity still holds exactly: first lag 422 s minus last
  lag 193 s = 229 s = git span 306 s minus hub span 77 s. The plateau
  is mechanical: positions 12-22 squash inside 03:46:18Z-03:46:56Z
  (38 s) while their hub flips pace 03:49:30Z-03:50:09Z, so the lag
  there is set by the hub clock, not by per-row apply time.
- READY->LANDED over the 20 stated: [1637 s, 2153 s], median
  2129.5 s. The subject (2140 s) is tied-5th-longest — long because
  its READY was early (7th), not because its landing leg was slow:
  its squash->LANDED lag (212 s) sits mid-fall in the wave's ladder.

## Findings

- **F1 (landing verified five ways, M).** One B4L-Fleet squash
  (`3a6e73d`), one file +498/-0, parent `42f1044` (git49, position 7),
  blob `8c92b7e2` identical at the squash, at builder tip `55d70e5`,
  and at HEAD, ancestor of HEAD. Position 8 of 22 in both clocks; the
  git order and hub order agree everywhere measurable.
- **F2 (chain complete on stated seconds; three NIC cells).** Filed
  (D) -> SEEN+READY combined (B) -> squash (M) -> LANDED (B) is fully
  pinned. Unpinned: the claim/pulse second (row 2), the SEEN's own
  second inside the combined note (row 3), and the hub note texts
  themselves (rows 5, 11). Improved over both prior cuts: the
  READY-named evidence sha `cc8495f` resolves in this clone and the
  remote branch tip `55d70e5` still exists (M, this run), so the
  builder->squash content identity is verifiable byte-for-byte
  (row 8) instead of resting on a dead pointer. The tip must still
  not be quoted as permanently resolvable — remote refs prune.
- **F3 (READY->LANDED 2140 s measured; queue-dominated).** 1928 s
  READY->squash (90.1%, lander queue + apply) + 212 s squash->LANDED
  (sweep lag) = 2140 s, tied-5th-longest of 20 stated, median
  2129.5 s. Quoting commit->note (212 s) as this row's wait
  understates it 10.1x; the value is long because the READY was
  early in the drain, and the READY-order position (7th) predicts it
  exactly.
- **F4 (first-try, bounded negative).** One squash, one file, no FIX
  leg named for this seat in the brief, no FIX-subject commit naming
  the row id, and the landed blob's own suite line green (`5093
  passed`, row 12). The two builder commits are both pre-READY on
  both clocks (evidence 03:05:24Z, READY-restate 03:11:03Z, hub
  READY 03:13:31Z): the restate is the house evidence-sha pattern,
  and by K05 a post-READY FIX cannot precede the READY note. A FIX
  with no new commit would be invisible to git, so first-try rests
  on this full set, not on the commit count alone.
- **F5 (READY-FIFO perfect; filing age near chance; lag plateaus).**
  170/0/1-tie over 171 stated-READY pairs at wave251 becomes
  189/0/1-tie over 190 at wave256 (tie git36/git49 at 03:13:29Z, this
  subject 2 s behind it); filing age 109/122 becomes 126/105 over
  231 pairs — still no predictive content. The squash->LANDED lag
  fall, monotonic at wave251, is fall-then-plateau here (422 s ->
  189-194 s from position 13 on): publish the lag series, never an
  assumed monotone ladder.
- **F6 (pooling trap persists at parity).** Filed->LANDED 4351 s
  pools 2211 s pre-READY (50.8%) with 2140 s landing treatment. The
  split is near-even again (54.1% at wave251, 92.0% at wave247), and
  a pooled ranking still ranks delivery wait (filed 02:36:40Z,
  mid-filing-order) as if it were landing slowness.
- **F7 (refill still probe-keyed in effect).** Flip 03:49:11Z, probes
  OPEN=0 at +118 s and +291 s, this refill row filed at +483 s (192 s
  after probe 2). The LANDED event, not the probe pair, is the
  earliest moment the seat is known free; the 483 s is measured seat
  idle this wave (22 seats x ~483 s in aggregate if all refills filed
  on the same cadence — that aggregate is tier D on the one decode,
  not a measured census of all 22 filings). Wave251 measured the
  same leg at 440 s: the cadence did not improve.
- **F8 (2 READY seconds NIC).** git37 (SEEN 03:13:18Z stated, READY
  second not stated in the allocation parenthetical) and git4 (no
  READY second stated) land at positions 4/22 in both clocks,
  consistent with READY-FIFO, but FIFO is proven over 20/22 seats,
  not 22. The gap is a brief-export gap, not a landing gap — the
  same export rule 2 below closes in code. Narrower than wave251's
  3 NIC seats, wider than zero.

## Ranked conclusion (first = do first)

Prior winners re-checked at this freeze (M): wave251 rule 1 (file
each zeroed seat's next row from the LANDED flip event) — **still
unadopted in effect**: this refill filed 483 s after the flip and
192 s after a probe that already knew (F7), worse than wave251's
440 s on the same seat; wave251 rule 2 (export the READY and LANDED
seconds per row in code) — **adopted in the brief, unadopted in
code**: this brief relays 20 READY seconds (plus git37's SEEN
second) and all 22 done seconds, which is what made F3-F6 arithmetic,
but `notes_of` still drops `at` (`burst/supervisor.py:102-106`, read
this run) and `RowResult` still carries no timestamp
(`superleader/landing_process.py:347-366`, read this run), and 2
READY seconds still arrive NIC (F8); wave251 rule 3 (order by READY,
publish position + spans) — **confirmed again** at 189/0/1-tie, with
the lag caveat of F5 (fall-then-plateau, endpoints 422-193=229 =
306-77 spans); wave251 rule 4 (split rankings at READY) — **confirmed**
(50.8% pre-READY here, F6); wave251 rule 5 (verify five ways) — **done
again and improved** (F1, F2 row 8): the builder tip now resolves
remotely and matches the squash blob.

1. **File each zeroed seat's next row from the LANDED flip event, not
   the probe pair.** This seat: flip 03:49:11Z, probes OPEN=0 at
   +118 s/+291 s, refill filed +483 s (F7). The supervisor already
   posts the LANDED note on that event; keying the refill to it
   recovers the measured 483 s on this seat (and, at the same cadence,
   ~483 s x 22) at zero new tool and zero new data. H01 applied to
   the refill leg: a landed row frees its seat at the flip, not at
   the census. Two waves running at 440-483 s on this seat is a
   measured cadence, not an anecdote.
2. **Export the READY second (and the LANDED second) per row in code,
   not only in the leader's brief.** Keep `at` in `notes_of`
   (`burst/supervisor.py:102-106`) and carry ready/landed timestamps
   on `RowResult` (`superleader/landing_process.py:347-366`, fields
   read this run) with a test asserting the fields are emitted per
   row (red first, then green). Adopted in the brief for 20/22 seats
   this wave — every leg above became arithmetic — but a drain whose
   brief omits a second is still a bound, and the READY second is
   still only combined with SEEN.
3. **Order and read a drain by the READY note, never by filing age,
   and publish position, both spans, and the full lag series.** This
   drain: READY-FIFO 189/0/1-tie, filing age 126/105 (no signal),
   lag 422 s falling to a 189-194 s plateau (endpoint identity
   422-193 = 306-77 holds; monotonicity does not — do not assume
   wave251's clean ladder recurs). With rule 2 both readings are
   readouts; without it the queue key has to be reconstructed from a
   brief, which is what this study did.
4. **Split every wait ranking at READY.** Filed->LANDED pools queue
   entry with landing treatment: this row's 4351 s is 2211 s
   pre-READY (50.8%) + 2140 s landing leg. Report filed->READY and
   READY->LANDED as separate legs (the taxonomy already in
   `tests/test_fill23_claim_to_land_1210.py`), or the ranking punishes
   seats for delivery wait they did not cause.
5. **Verify the landed sha five ways before any chain cell is
   written, and record only resolvable shas.** Done here for
   `3a6e73d` (F1). This wave the builder tip `55d70e5` resolves via
   the preserved remote ref and its blob matches the squash exactly
   (F2 row 8) — keep that practice (evidence sha + final restate
   commit both on the branch), while treating the ref itself as
   perishable evidence, not an archive.

**Winner: rule 1, executed first** — file the next row from the
LANDED flip event the supervisor already posts. It is the only lesson
that returns measured minutes on the very next wave with no new
schema: this seat sat zero for 483 s behind a probe pair that already
knew at +118 s, the second wave running on this seat at 440+ s. Rule
2 makes the readiness legs mechanical in code (the brief proved the
payoff four waves running now); rules 3-5 keep the reading and the
reporting honest.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill22b brief `t_261213035714572102` (git30 allocation: subject row `t_261213023640935da3` done 2026-12-13T03:49:11Z, SEEN+READY 03:13:31Z; burst_lander sweep window 03:48:50Z-03:50:09Z over the 22 seats with each seat's done second and, for the 20 non-NIC seats, SEEN+READY second (git37 SEEN-only, git4 unstated); leader probes 03:51:09Z and 03:54:02Z OPEN=0 each, identical zero-set; READY remainder 7 claimed READY at last scan; scoped landed >=1192, cycle256; restore target open >=50 / every-seat >=1) | 2026-12-13 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `1d13db1` (committer 2026-12-13T03:59:20Z), audit freeze 2026-12-13T04:03:25Z: five-way identity of `3a6e73d`, blob equality `8c92b7e2`, parent `42f1044`, builder commits `cc8495f`/`55d70e5` and remote ref `origin/burst/t_261213023640935da3` at `55d70e5`, the 22-commit cohort table (short shas/stamps per seat), one B4L-Fleet squash per relayed row id (22/22), no FIX-subject commit for the subject id, row-id decodes verified 22/22, `git log --all -- studies/git30-wave256-landing-1212.md` = 0 lines, UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed file `studies/git30-wave251-landing-1212.md` (squash `3a6e73d`, committer 2026-12-13T03:45:39Z, +498/-0): 5-part FIRST-GO note (lines 74-148), evidence table (lines 198-215), legs (lines 224-233), ranked conclusion (lines 339-401), READY section (lines 475-498) with in-blob branch `burst/t_261213023640935da3`, evidence sha `cc8495f` and the in-blob suite line | 2026-12-13 | tool (within 60d) |
| S4 | Subject's subject file `studies/git30-wave247-landing-1212.md` (this seat's wave247 cut, as cited inside S3): the tier/leg house forms and the READY-export rule this study re-checks | 2026-12-13 | tool (within 60d) |
| S5 | Sister payloads landed in the same wave256 sweep (M, this run): the twenty-one other relayed payloads listed in the cohort table with their squash shas/stamps (git26 `6d0fb38` through git4 `c4dedcc`), plus interleaved non-wave256 squashes noted in Freezes | 2026-12-13 | tool (within 60d) |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147` (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method (validated 2026-12-10) and the claim->READY->commit->LANDED leg taxonomy this study's legs follow | 2026-12-12 | method (within 2y) |
| S7 | `burst/supervisor.py:102-106` (read at HEAD this run): `notes_of` drops note `at`, so hub note seconds are tier B via the brief and never re-measured in this clone | 2026-12-13 | tool (within 60d) |
| S8 | `superleader/landing_process.py:347-366` (read at HEAD `1d13db1` this run): the landing pass whose `RowResult` carries row/branch/sha fields but no timestamp, which rule 2 extends | 2026-12-13 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py:1-8` (read at HEAD this run): the 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-13 | tool (within 60d) |
| S10 | This worktree's pre-existing unstaged `opencode.json` harness edit (provider/model seat configuration, observed at claim time): never staged by this row, per this seat's standing CHECK note | 2026-12-13 | tool (within 60d) |

Ten dated sources; tool sources S1-S5, S7-S10 are within 60 days of
2026-12-13, method source S6 within 2 years. Hub note seconds
(SEEN+READY, LANDED, probes) are brief tier B (S1); the claim/pulse
second for this seat and the hub READY seconds of git4/git37
are NIC in this brief and are never interpolated. Nothing hub-side
was re-measured in this clone and no number above rests on an
invented timestamp.

## Risks

- Every hub second in this study is brief tier B; the 2140 s is
  arithmetic on two stated seconds, not a replay. If a hub export
  disagrees with the 03:49:11Z flip or the 03:13:31Z READY, F3 and
  rule 2 must be re-issued, not patched.
- The subject SEEN second is combined with READY and the claim/pulse
  second is NIC, so the 2211 s filed->READY leg is a pooled interval,
  not a measured work time (F2, F6). The builder commits inside it
  (03:05:24Z, 03:11:03Z) bound the seat-work sub-leg only loosely:
  claim and brief-read time before the first builder commit remain
  unattributed.
- n=20 stated READYs inside a 22-seat sweep. The READY-FIFO reading
  (189/0/1-tie) rests on 20 READY seconds from one brief; the cohort
  medians are over the same 20. All are reported as such, and the 2
  READY-NIC seats are excluded from every READY series, never
  imputed (F8).
- The lag identity (422-193 = 306-77) is endpoint arithmetic under
  order-preserving clocks; the interior lag series is measured, not
  assumed, and its plateau (F5) is not a replay of the lander's
  internals — the queue term is measured from stated seconds, not
  read from the lander's queue file (that file is hub-side and absent
  here).
- Other-open-row states (READY remainder 7 claimed, fill23
  mirror-only claimed, scoped landed >=1192, open >=50 target) are
  brief tier B at the 03:54:02Z probe; the git-visible sweep is the
  only later work this audit read.
- First-try is a bounded negative (F4): a FIX with no new commit is
  invisible to git. The preserved remote branch ref (row 9) makes
  builder==squash verifiable at this freeze only; after pruning,
  this wave's chain degrades to the wave251 form.

## FILES

studies/git30-wave256-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave256-landing-1212.md`
  — red first (exit 2, no file, measured 2026-12-13T04:03:25Z), green
  count carried on the READY note below (floor >= 5); the count is
  re-measured after every restatement of that note, since the note
  itself carries dated lines.
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave256-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Full suite: `python3 -m pytest -q` — last line carried on the READY
  note. This row adds no code; the count is measured on the committed
  state by the checker sub-agent and reported on the READY note.
- `git status --porcelain` — before commit shows only this studies
  file added plus the pre-existing unstaged harness `opencode.json`
  edit, which is not this row's; every commit this row made touches
  this one studies file only (`git show --stat`, per commit).

## READY

READY: branch `burst/t_261213035714572102`; evidence commit: the first
commit that adds this file — its sha is recorded on the line below
after the commit, and on the row note (the supervisor pushes). One
new file: `studies/git30-wave256-landing-1212.md`.

- Evidence commit:
  `bec47187862b7414b7016b211f7efc536aba4e79` (first commit adding this
  file; the final commit re-states this READY line only)

CHECK output (measured 2026-12-13, re-run after this restatement):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave256-landing-1212.md` = 40 (exit 0,
floor >= 5, re-measured after this restatement); freshness
`python3 tools/study_freshness_check.py
studies/git30-wave256-landing-1212.md` = exit 0, `dated=16
oldest=2026-12-10 reference=2026-12-13`; full suite
`python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed
in 151.51s (0:02:31)` (exit 0, checker sub-agent run on the committed
state at evidence commit `bec4718`). `git status --porcelain` before
commit showed only this studies file added plus the pre-existing
unstaged harness `opencode.json` edit, never staged by this row;
every commit this row made touches this one studies file only.
