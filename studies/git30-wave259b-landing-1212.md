# git30 wave259b landing 2026-12-13: git30's fill22b row t_261213035714572102 lands 2nd of 10 with READY->LANDED 2074 s, 2nd-longest of the 9 stated READYs — READY-FIFO 36/0/0 while filing age is 20/25 over 45 pairs, 82.0% of its wait is READY->squash queue, and its refill again filed exactly 483 s after the flip

Slug: `git30-wave259b-landing-1212` · Study date: 2026-12-13 · Seat: git30 ·
Subject row: `t_261213035714572102` (SL-GOAL fill22b, cycle256 replacements —
this seat's own just-landed row, hub done 2026-12-13T04:46:59Z, **2nd of
10 relayed flips** of the wave259b sweep) · This row:
`t_261213045502efdf77` (SL-GOAL fill10b, cycle259 replacements, filed
2026-12-13T04:55:02Z decoded).

FILES: studies/git30-wave259b-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git30-wave259b-landing-1212.md` was absent in this worktree
  (brief CHECK red first, exit 2, 2026-12-13T05:05:04Z, below) and
  `git log --all --oneline -- studies/git30-wave259b-landing-1212.md`
  returned 0 lines this run, so no sibling row landed this file first.
  Each of the 10 fill10b seats keeps its own slug, so no collision and
  this seat does not stand down.
- The subject row's landing is clean: exactly one squash subject names
  its row id in the clone (`543a9bb`, this run), one file, and this
  brief names no FIX round for this seat. The subject's own landed
  artefact `studies/git30-wave256-landing-1212.md` is readable in the
  clone and carries its row note with branch
  `burst/t_261213035714572102` (in-blob,
  `studies/git30-wave256-landing-1212.md:525`), so no
  brief-not-readable / BRIEF-MIRROR wait applies to this seat; the
  brief's BURST 404 mirror remainder is other rows, cited and not
  re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is
  harness seat configuration, never staged by this row — the same edit
  recorded in-tree by this seat's prior cuts
  (`studies/git30-wave256-landing-1212.md:30-34`).

Brief CHECK red first (2026-12-13T05:05:04Z, before this write):
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave259b-landing-1212.md` exits 2 (no such file). The
measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Wave259b sweep, git clock for the 10 relayed seats (tier M, this
  run): squashes 2026-12-13T04:40:41Z-2026-12-13T04:44:37Z (236 s
  span), sorted order git43 `ead2a1a` first to git37 `aa0879d` last;
  the subject's parent is `ead2a1a` (git43, relayed position 1).
  Interleaved non-wave259b squash commits sit between some of these
  on main, so the 10 are an order, not claimed as one contiguous
  segment.
- Wave259b sweep, hub clock (tier B, this brief): hub done
  04:46:41Z-04:47:36Z window, ten seats, git43 first at 04:46:41Z and
  git37 last at 04:47:36Z; the subject is the 2nd flip (55 s hub span
  over the 10 stated seconds).
- Leader recount after the wave (tier B): probes 04:50:16Z and
  04:52:22Z, OPEN=0 on each of the ten seats, identical zero-set. Both
  probes postdate every relayed flip (probe 1 is 197 s after the
  subject flip, probe 2 is 323 s after it).
- Clone HEAD freeze: `aa0879d1fec5106a736b54768d82127ce755d83f`,
  committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z (git,
  tier M); every M cell below was read at that HEAD. Audit freeze
  2026-12-13T05:05:04Z (`date -u`, this run, at this file's red CHECK;
  the first write follows within minutes).
- My own row filed 2026-12-13T04:55:02Z (row-id decode, tier D) —
  483 s after the subject flip and 160 s after the second probe,
  which is why this study exists.
- Everything below is true only at its stated freeze. The brief's
  other open-row context (scoped landed >=1239, cycle259; the fill's
  stated restore target open >=50 and every-seat >=1; fill25's 25 rows
  created successfully despite a leader-side timeout and explicitly
  NOT part of this wave) is brief tier B at the 04:52:22Z probe,
  quoted and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's
check; that path does not exist here (`ls tools/test_study_door.py`
fails this run; only `tools/study_freshness_check.py` exists), so per
in-tree precedent (`studies/git30-wave256-landing-1212.md:82-88`) the
note ships inside the deliverable. It is not claimed that the named
door test passes.

- **ASKS:** fill10b git30 allocation: audit this seat's own
  just-landed row `t_261213035714572102` (hub done
  2026-12-13T04:46:59Z, SEEN+READY 04:12:25Z) from hub row/note
  evidence to dated sources plus one ranked conclusion: its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try vs FIX-rounds, then >=5 dated sources and a
  ranked fleet lesson (first = do first). One new file, this slug;
  nothing else changes. Stand down if the same file landed first from
  another row.
- **BEST:** Extend, do not rebuild. The subject's own landed artefact
  `studies/git30-wave256-landing-1212.md` (squash `543a9bb`, this
  sweep) already fixed this seat's tier labels, evidence-table,
  two-clocks and leg forms — and closed its own subject chain at a
  measured READY->LANDED 2140 s (`studies/git30-wave256-landing-1212.md:236-245`).
  What is new here and measurable nowhere earlier for this seat: the
  subject is that wave256 study row itself, landed **2nd of 10** in
  both clocks, the wave's READY-FIFO perfect over the 9 stated READYs
  (36/0/0) while filing age stays near chance (20/25), the
  squash->LANDED lag falling 360 s -> 179 s with an early bump (not
  monotonic), and — a regression against wave256 — the builder tip
  and its in-blob evidence sha no longer resolve in this clone, so
  builder==squash identity is no longer verifiable. No new tool; the
  cohort table below is this seat's existing house form, one wave
  narrower.
- **DATA:** Measured this run at HEAD `aa0879d` (committer
  2026-12-13T04:44:37Z). Subject squash
  `543a9bbc1ae573efdd7ae6cca72b30f5ca6bb996` (committer
  2026-12-13T04:40:45Z, stored 2026-12-12T23:40:45-05:00), parent
  `ead2a1a` (git43), one file
  `studies/git30-wave256-landing-1212.md` +546/-0, blob
  `84f455578f9eec30d25b9bc019c977287a6ac944` identical at the squash
  and at HEAD, ancestor of HEAD (exit 0), exactly one squash per
  relayed row id (10/10 this run). The in-blob evidence sha recorded
  by the subject (`bec4718`, `studies/git30-wave256-landing-1212.md:531`)
  does NOT resolve in this clone this run (`git cat-file` exit 128)
  and no `burst/t_261213035714572102` ref exists locally or remotely
  this run — unlike wave256, where the tip resolved (M negative).
  Row-id decodes verified 10/10 this run: first 12 digits as
  YYMMDDHHMMSS UTC (method
  `tests/test_fill23_claim_to_land_1210.py` filing definition,
  validated 2026-12-10). Hub seconds come from this brief only — the
  board is hub-side, and in-tree `notes_of` drops note `at`
  (`burst/supervisor.py:102-106`, still true at HEAD read this run) —
  so every hub second is tier B, never re-measured here.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the
  subject's identity — done in DATA; (3) build the 10-row relayed
  cohort table (landing order, filed decodes, hub seconds, git
  squashes) from one measured script, with the 1 READY-NIC seat
  named, not filled in; (4) grade the subject's chain per leg with a
  tier per cell; (5) compute the legs and cohort statistics
  (READY-order concordance, filing-age concordance, spans, lag
  series, READY->LANDED distribution) with stdlib `datetime` on
  labelled inputs; (6) findings F1-F8, ranked conclusion re-checking
  the wave256 winners, sources, then CHECK + freshness + full suite;
  (7) reader + checker sub-agents for the read-back and the run, per
  this row's working rules.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave259b-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain
  tabulated with a tier per cell, LANDED second 04:46:59Z (B) with the
  landing squash identified (M); READY->LANDED stated as the measured
  2074 s (B,B) with its 1700 s READY->squash term; cohort table 10
  relayed rows (9 stated READYs + 1 named NIC), with both spans and
  the lag series; >=5 dated sources inside thresholds (freshness exit
  0); ranked conclusion winner first; every commit this row made
  touches this one studies file only (`git show --stat` per commit),
  and `git status --porcelain` before commit shows only this file
  added plus the pre-existing unstaged harness `opencode.json` edit;
  full suite green with its count on the READY note.

## Question

The subject row is this seat's own fill22b row — the wave256 study
itself — SEEN+READY at 2026-12-13T04:12:25Z (brief) and flipped done
at 2026-12-13T04:46:59Z (brief) as the 2nd of 10 relayed flips of a
sweep whose git clock ran 04:40:41Z-04:44:37Z and whose hub clock ran
04:46:41Z-04:47:36Z. What is its true note chain, what is its honest
READY->LANDED, was it first-try, and what does a small early-drain
landing whose builder tip no longer resolves say about ordering a
landing pass and about quoting a row's wait?

Answer, up front: the landing is on main and verified (F1); the chain
is complete on the hub seconds the brief states — filed
2026-12-13T03:57:14Z, SEEN+READY 04:12:25Z, squash 04:40:45Z, LANDED
04:46:59Z — with only the claim/pulse split and the SEEN's own second
inside the combined note unpinned (F2); **READY->LANDED is a measured
2074 s (34m34s), 2nd-longest of the 9 stated values**, and 1700 s of
it is READY->squash queue wait against a 374 s sweep lag, so quoting
commit->note as the latency understates this row's wait 5.5x (F3);
the row is **first-try** on the git evidence — one squash, one file,
no FIX leg named for this seat (F4), though the builder==squash
identity check possible at wave256 is no longer available (F2);
**the pass is READY-FIFO, 36 pairs concordant, 0 discordant, 0 tied
over the 9 stated READYs, while filing age is near chance at 20/25
over 45 pairs** — the subject's landing position was set by its READY
second (2nd), not its filing (5th) (F5); and the subject's
filed->LANDED total of 2985 s pools a 911 s pre-READY leg (30.5%)
with the 2074 s landing leg, so any wait ranking that pools
filed->LANDED still misranks this row (F6). The refill leg is again
exactly 483 s after the flip (160 s after the second probe, which
already read OPEN=0), so filing the next row from the LANDED event —
not the probe pair — remains this wave's first lesson, now a
three-wave cadence on this seat (F7, ranked conclusion).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured: commit objects read this
run at HEAD `aa0879d`, clone freeze 2026-12-13T04:44:37Z), **B**
(brief-relayed: this row's fill10b brief; the hub board is not in this
clone), **D** (derived: row-id first 12 digits as YYMMDDHHMMSS UTC,
method `tests/test_fill23_claim_to_land_1210.py`, or stdlib
`datetime` subtraction on labelled inputs), **B-text** (quoted by a
file inside this clone) or **NIC** (searched for, not found; never
interpolated). Two clocks are kept apart throughout: `commit_at`
(committer UTC, M) and `note_at` (hub note, B). Landing equivalence
is tested by subject-naming squash count, `git show` stat,
`merge-base --is-ancestor`, blob hash at the squash vs at HEAD, and
parent identity; builder-tip blob equality is attempted and reported
NIC-negative this wave (row 8).

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261213035714572102` (id digits `261213035714`) | 2026-12-13T03:57:14Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / pulse flip to todo | second not stated in this brief for this seat | NIC (brief) / B absence | Nothing alone — the filed->READY leg below cannot be split into claim wait vs seat work | Whether the row sat in todo, was claimed, or waited on a mirror before SEEN |
| 3 | SEEN note | not separated from READY in this brief; the brief states one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 04:12:25Z | The SEEN's own second, or the exact pytest line it carried (see row 12) |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git30-wave256-landing-1212.md:80-159`) | B-text (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the kit's named door test ran — `tools/test_study_door.py` is absent in this checkout |
| 5 | READY note (at/by/sha) | **at 2026-12-13T04:12:25Z** (B, 2nd in READY order of the 9 stated); by the git30 seat; branch `burst/t_261213035714572102`, evidence sha `bec47187862b7414b7016b211f7efc536aba4e79` recorded in-blob (`studies/git30-wave256-landing-1212.md:525-532`) — that sha does NOT resolve in this clone this run (M negative, `git cat-file` exit 128) and no such branch ref exists locally or remotely this run | B (at) / B-text (document) / M negative (sha) | The row self-flagged READY with a named branch, 1700 s before its landed squash | The hub note's own text, or builder==squash content identity (row 8) |
| 6 | FIX round(s) after READY (K05) | none named in this brief for this row; no FIX-subject commit names this row id in the clone (grep this run = the one squash only) | B negative / M negative | No hold condition fired for this row at the audit freeze | A first-try PASS by itself — see F4 for the full evidence set |
| 7 | Landed squash naming seat git30 + row id | **`543a9bbc1ae573efdd7ae6cca72b30f5ca6bb996`**, exactly one squash, committer 2026-12-13T04:40:45Z, parent `ead2a1a` (git43, relayed position 1), relayed position 2 of 10, one file `studies/git30-wave256-landing-1212.md` +546/-0 | M | This sweep's landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `84f455578f9eec30d25b9bc019c977287a6ac944` identical at `543a9bb:studies/git30-wave256-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0); builder tip NOT resolvable this run (row 5), so the wave256 three-way blob check degrades to squash==HEAD | M / M negative | The study at HEAD is byte-for-byte the landed squash — PASS-ID on the landed artefact | Builder==squash identity, or that the in-blob evidence sha ever resolved here |
| 9 | Pre-land seat branch | branch `burst/t_261213035714572102` absent as local and remote-tracking ref this run; only this row's own branch `burst/t_261213045502efdf77` exists locally | M negative | The seat branch tip that fed the squash is gone from this clone — evidence for this row is the squash plus the in-blob READY text only | The branch's fate hub-side, or its tip content |
| 10 | Hub LANDED flip | 2026-12-13T04:46:59Z — **2nd of 10 relayed flips** of the sweep (git43 first 04:46:41Z) | B (brief) | Position on the hub clock; commit->note 374 s (D, F3) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing squash is `543a9bb` | NIC (note) / M (identified squash) | The sha a LANDED note for this row must have recorded is pinned by identity | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed in 151.51s` (exit 0), recorded in the landed file's own READY section (`studies/git30-wave256-landing-1212.md:541-543`) | B-text (in blob) | The row landed green; pre-land FIX rounds would have shown as a hold — none exist | A count at an arbitrary later commit (later HEADs are re-measured on this row's READY note) |
| 13 | Leader OPEN=0 probes | 04:50:16Z (+197 s after the subject flip) and 04:52:22Z (+323 s), identical zero-set over the 10 seats | B | The seat was zeroed by this wave, hence this fill10b study exists; both probes postdate every relayed flip | The probes' scope beyond the 10 relayed seats, or any claim/READY second beyond row 5 |
| 14 | Audit freeze for this study | HEAD `aa0879d` committer 2026-12-13T04:44:37Z; audit freeze 2026-12-13T05:05:04Z | M | The state every M cell above was read at | Any hub-side state after 04:46:59Z |

Read strictly: rows 7-8 are the strongest facts (M). Row 5's READY
second is tier B, so 2074 s is a **measured** span on two stated
seconds, not a replay — and both seconds are the brief's, which is
exactly the datum the standing rule asked to be exported at landing.
Hub note text is NIC throughout; nothing hub-side was re-measured in
this clone.

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 5) | 911 s (15m11s) | D -> hub note (B) | D; unsplittable (row 2) — claim wait, brief read and seat work pooled |
| READY -> landed squash (5 -> 7) | **1700 s (28m20s)** | hub note (B) -> committer (M) | D; pure lander-side queue + apply wait; the subject READY'd 2nd and squashed 2nd |
| landed squash -> LANDED note (7 -> 10) | **374 s (6m14s)** | committer (M) -> hub note (B) | D; the sweep lag for relayed position 2 of 10, inside the wave's 360 s -> 179 s fall with an early bump (F5) |
| **READY -> LANDED (total, 5 -> 10)** | **2074 s (34m34s)** | hub note (B) -> hub note (B) | **measured** — 2nd-longest of the 9 stated values [1903 s, 2090 s], median 2053 s; no interior NIC leg, because this brief states both seconds (subject only) |
| filed -> LANDED note | 2985 s (49m45s) | D -> hub note (B) | D; a total, not a work time — 30.5% of it is the pre-READY leg |
| filed -> landed squash | 2611 s (43m31s) | D -> committer (M) | D |

## Cohort — all 10 relayed seats (landing order; git order = hub order)

Squash shas/stamps are tier M (this run); filed is tier D (decode,
verified 10/10); READY and done are tier B (this brief).
READY->LANDED is tier D on (B,B) inputs where stated, NIC for the
1 seat whose READY second this brief does not state (git37 states a
SEEN second 04:29:14Z only).

| Pos | Seat | Row | Filed (D) | SEEN+READY (B) | Squash (M, UTC) | Done (B) | READY->LANDED |
|---|---|---|---|---|---|---|---|
| 1 | git43 | `t_261213035726d1f810` | 03:57:26 | 04:11:51 | `ead2a1a` 04:40:41 | 04:46:41 | 2090 s |
| 2 | **git30** | **`t_261213035714572102`** | **03:57:14** | **04:12:25** | **`543a9bb` 04:40:45** | **04:46:59** | **2074 s** |
| 3 | git23 | `t_261213035706fb10b3` | 03:57:06 | 04:12:47 | `3616340` 04:40:50 | 04:47:08 | 2061 s |
| 4 | git28 | `t_261213035713991420` | 03:57:13 | 04:12:50 | `09e984b` 04:40:54 | 04:47:12 | 2062 s |
| 5 | git48 | `t_261213035730f63463` | 03:57:30 | 04:13:04 | `281a96d` 04:41:05 | 04:47:15 | 2051 s |
| 6 | git34 | `t_261213035718eff021` | 03:57:18 | 04:13:05 | `eb9bf0c` 04:41:26 | 04:47:18 | 2053 s |
| 7 | git25 | `t_2612130357106f483c` | 03:57:10 | 04:13:28 | `42174df` 04:42:22 | 04:47:21 | 2033 s |
| 8 | git24 | `t_261213035708740a4f` | 03:57:08 | 04:14:44 | `13179f8` 04:43:37 | 04:47:25 | 1961 s |
| 9 | git26 | `t_261213035711445552` | 03:57:11 | 04:15:49 | `85455dd` 04:44:12 | 04:47:32 | 1903 s |
| 10 | git37 | `t_261213035721e7ad6a` | 03:57:21 | NIC (SEEN 04:29:14) | `aa0879d` 04:44:37 | 04:47:36 | NIC |

All times 2026-12-13 UTC. Cohort statistics (computed this run,
stdlib `datetime` on the labelled inputs above):

- Git order = hub order over all 10; READY order = both over the 9
  stated READYs, with the 1 READY-NIC seat (git37) last in both
  clocks consistently (its stated SEEN second 04:29:14Z is also the
  latest SEEN in the wave — consistent, but a SEEN second is not a
  READY second and is not counted as one). No order inversion
  anywhere in the measurable cohort.
- READY-FIFO: 36 concordant, 0 discordant, 0 tied over 36 pairs of
  the 9 stated READYs (both against done order and squash order).
- Filing-age vs landing order: 20 concordant, 25 discordant, 0 tied
  over all 45 pairs of 10 — near chance (expectation 22.5). Filings
  here are a tight cluster (03:57:06Z-03:57:30Z, 24 s) yet order
  still does not follow them (git23 filed first, lands 3rd; git48
  filed last, lands 5th; the subject filed 5th, lands 2nd).
- Spans: git 236 s, hub 55 s, READY 238 s. Squash->LANDED lag by
  position: 360, **374 (subject)**, 378, 378, 370, 352, 299, 228,
  200, 179 s. The lag bumps up for the first 4 positions then falls
  — **not monotonic this wave**. Endpoint identity still holds
  exactly: first lag 360 s minus last lag 179 s = 181 s = git span
  236 s minus hub span 55 s. The early bump is mechanical: the first
  five squashes land inside 24 s (04:40:41Z-04:41:05Z) while their
  hub flips pace 04:46:41Z-04:47:15Z, so the lag there is set by the
  hub clock, not by per-row apply time.
- READY->LANDED over the 9 stated: [1903 s, 2090 s], median 2053 s.
  The subject (2074 s) is 2nd-longest — long because its READY was
  early (2nd), not because its landing leg was slow: its
  squash->LANDED lag (374 s) sits at the wave's early bump.

## Findings

- **F1 (landing verified, M).** One squash (`543a9bb`), one file
  +546/-0, parent `ead2a1a` (git43, position 1), blob `84f45557`
  identical at the squash and at HEAD, ancestor of HEAD. Position
  2 of 10 in both clocks; the git order and hub order agree
  everywhere measurable.
- **F2 (chain complete on stated seconds; builder identity lost).**
  Filed (D) -> SEEN+READY combined (B) -> squash (M) -> LANDED (B)
  is fully pinned. Unpinned: the claim/pulse second (row 2), the
  SEEN's own second inside the combined note (row 3), the hub note
  texts (rows 5, 11), and — new this wave — the builder tip itself:
  the in-blob evidence sha `bec4718` does not resolve in this clone
  and no branch ref survives (rows 5, 9). At wave256 this seat could
  verify builder==squash byte-for-byte via a preserved remote ref;
  that check is gone one wave later. The ref was recorded then as
  perishable; the perish happened.
- **F3 (READY->LANDED 2074 s measured; queue-dominated).** 1700 s
  READY->squash (82.0%, lander queue + apply) + 374 s
  squash->LANDED (sweep lag) = 2074 s, 2nd-longest of 9 stated,
  median 2053 s. Quoting commit->note (374 s) as this row's wait
  understates it 5.5x; the value is long because the READY was
  early in the drain, and the READY-order position (2nd) predicts
  it exactly.
- **F4 (first-try, bounded negative).** One squash, one file, no FIX
  leg named for this seat in the brief, no FIX-subject commit naming
  the row id, and the landed blob's own suite line green (`5093
  passed`, row 12). Unlike wave256 there is no second builder commit
  visible in this clone at all (row 9) — the squash is the only git
  artefact, so first-try rests on the brief negative plus the green
  in-blob suite, not on a commit sequence. A FIX with no new commit
  would be invisible to git, so first-try rests on this full set,
  not on the commit count alone.
- **F5 (READY-FIFO perfect; filing age near chance; lag non-monotone).**
  189/0/1-tie over 190 stated-READY pairs at wave256 becomes 36/0/0
  over 36 at wave259b (no tied READY second this wave); filing age
  126/105 becomes 20/25 over 45 pairs — still no predictive content.
  The squash->LANDED lag is not a clean fall: it bumps 360 -> 374 ->
  378 -> 378 -> 370 -> 352 then falls 299 -> 228 -> 200 -> 179.
  Publish the lag series, never an assumed monotone ladder.
- **F6 (pooling trap persists, smaller share).** Filed->LANDED
  2985 s pools 911 s pre-READY (30.5%) with 2074 s landing
  treatment. The split duty cycle moved (50.8% pre-READY at
  wave256, 54.1% at wave251, 92.0% at wave247), and a pooled ranking
  still ranks delivery wait (filed 03:57:14Z, 5th of 10 filings) as
  if it were landing slowness.
- **F7 (refill cadence repeats exactly).** Flip 04:46:59Z, probes
  OPEN=0 at +197 s and +323 s, this refill row filed at +483 s
  (160 s after probe 2). The subject's three-wave refill leg on
  this seat now reads 440 s (wave251), 483 s (wave256), 483 s
  (wave259b) — the last two identical to the second. The LANDED
  event, not the probe pair, is the earliest moment the seat is
  known free; the 483 s is measured seat idle this wave.
- **F8 (1 READY second NIC, same seat as wave256).** git37 (SEEN
  04:29:14Z stated, READY second not stated in the allocation
  parenthetical) lands 10th in both clocks, consistent with
  READY-FIFO, but FIFO is proven over 9/10 seats, not 10. The gap
  is a brief-export gap, not a landing gap — the same export rule
  2 below closes in code. Narrower than wave256's 2 NIC seats.

## Ranked conclusion (first = do first)

Prior winners re-checked at this freeze (M): wave256 rule 1 (file
each zeroed seat's next row from the LANDED flip event) — **still
unadopted in effect**: this refill filed 483 s after the flip and
160 s after a probe that already knew (F7), identical to wave256's
483 s on the same seat; wave256 rule 2 (export the READY and LANDED
seconds per row in code) — **adopted in the brief, unadopted in
code**: this brief relays 9 READY seconds (plus git37's SEEN
second) and all 10 done seconds, which is what made F3-F6
arithmetic, but `notes_of` still drops `at`
(`burst/supervisor.py:102-106`, read this run) and `RowResult`
still carries no timestamp (`superleader/landing_process.py:347`
class definition, read this run), and 1 READY second still arrives
NIC (F8); wave256 rule 3 (order by READY, publish position + spans)
— **confirmed again** at 36/0/0, with the lag caveat of F5 (bump
then fall, endpoints 360-179=181 = 236-55 spans); wave256 rule 4
(split rankings at READY) — **confirmed** (30.5% pre-READY here,
F6); wave256 rule 5 (verify five ways, record only resolvable shas)
— **done again and regressed** (F1, F2): the squash verifies, but
the builder tip that made wave256's check three-way is gone, which
is exactly why records must point at resolvable objects at audit
time and why the squash, not the branch, is the durable artefact.

1. **File each zeroed seat's next row from the LANDED flip event, not
   the probe pair.** This seat: flip 04:46:59Z, probes OPEN=0 at
   +197 s/+323 s, refill filed +483 s (F7) — the second consecutive
   wave at exactly 483 s on git30, third running at 440-483 s. The
   supervisor already posts the LANDED note on that event; keying
   the refill to it recovers the measured 483 s on this seat at zero
   new tool and zero new data. H01 applied to the refill leg: a
   landed row frees its seat at the flip, not at the census. Two
   identical seconds running is a measured cadence, not an anecdote.
2. **Export the READY second (and the LANDED second) per row in code,
   not only in the leader's brief.** Keep `at` in `notes_of`
   (`burst/supervisor.py:102-106`) and carry ready/landed timestamps
   on `RowResult` (`superleader/landing_process.py:347`, read this
   run) with a test asserting the fields are emitted per row (red
   first, then green). Adopted in the brief for 9/10 seats this
   wave — every leg above became arithmetic — but a drain whose
   brief omits a second is still a bound, and the READY second is
   still only combined with SEEN.
3. **Order and read a drain by the READY note, never by filing age,
   and publish position, both spans, and the full lag series.** This
   drain: READY-FIFO 36/0/0, filing age 20/25 (no signal), lag
   360 s bumping to 378 s then falling to 179 s (endpoint identity
   360-179 = 236-55 holds; monotonicity does not — do not assume
   wave256's fall-then-plateau recurs either). With rule 2 both
   readings are readouts; without it the queue key has to be
   reconstructed from a brief, which is what this study did.
4. **Split every wait ranking at READY.** Filed->LANDED pools queue
   entry with landing treatment: this row's 2985 s is 911 s
   pre-READY (30.5%) + 2074 s landing leg. Report filed->READY and
   READY->LANDED as separate legs (the taxonomy already in
   `tests/test_fill23_claim_to_land_1210.py`), or the ranking punishes
   seats for delivery wait they did not cause.
5. **Verify the landed sha before any chain cell is written, and
   treat the squash — not the builder branch — as the durable
   record.** Done here for `543a9bb` (F1). This wave the builder
   tip and its in-blob evidence sha are unresolvable in the clone
   (F2, rows 5/9): a branch ref is perishable evidence inside one
   wave. Keep the evidence-sha-in-blob practice, but audit against
   the squash at freeze time and never quote a branch tip as
   permanently resolvable.

**Winner: rule 1, executed first** — file the next row from the
LANDED flip event the supervisor already posts. It is the only lesson
that returns measured minutes on the very next wave with no new
schema: this seat sat zero for 483 s behind a probe pair that
already knew at +197 s, the second wave running at exactly 483 s.
Rule 2 makes the readiness legs mechanical in code (the brief proved
the payoff again); rules 3-5 keep the reading and the reporting
honest.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill10b brief `t_261213045502efdf77` (git30 allocation: subject row `t_261213035714572102` done 2026-12-13T04:46:59Z, SEEN+READY 04:12:25Z; burst_lander sweep window 04:46:41Z-04:47:36Z over the 10 seats with each seat's done second and, for the 9 non-NIC seats, SEEN+READY second (git37 SEEN-only); leader probes 04:50:16Z and 04:52:22Z OPEN=0 each, identical zero-set; scoped landed >=1239, cycle259; restore target open >=50 / every-seat >=1) | 2026-12-13 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `aa0879d` (committer 2026-12-13T04:44:37Z), audit freeze 2026-12-13T05:05:04Z: identity of `543a9bb`, blob equality `84f45557`, parent `ead2a1a`, the 10-commit cohort table (short shas/stamps per seat), one squash per relayed row id (10/10), no FIX-subject commit for the subject id, row-id decodes verified 10/10, `git log --all -- studies/git30-wave259b-landing-1212.md` = 0 lines, in-blob evidence sha `bec4718` unresolvable (exit 128), UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed file `studies/git30-wave256-landing-1212.md` (squash `543a9bb`, committer 2026-12-13T04:40:45Z, +546/-0): 5-part FIRST-GO note (lines 80-159), evidence table (lines 212-227), legs (lines 238-245), ranked conclusion (lines 377-445), READY section (lines 523-546) with in-blob branch `burst/t_261213035714572102`, evidence sha `bec4718` and the in-blob suite line | 2026-12-13 | tool (within 60d) |
| S4 | Subject's subject file `studies/git30-wave251-landing-1212.md` (this seat's wave251 cut, as cited inside S3): the tier/leg house forms and the READY-export rule this study re-checks | 2026-12-13 | tool (within 60d) |
| S5 | Sister payloads landed in the same wave259b sweep (M, this run): the nine other relayed payloads listed in the cohort table with their squash shas/stamps (git43 `ead2a1a` through git37 `aa0879d`), plus interleaved non-wave259b squashes noted in Freezes | 2026-12-13 | tool (within 60d) |
| S6 | `tests/test_fill23_claim_to_land_1210.py` (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method (validated 2026-12-10) and the claim->READY->commit->LANDED leg taxonomy this study's legs follow | 2026-12-12 | method (within 2y) |
| S7 | `burst/supervisor.py:102-106` (read at HEAD this run): `notes_of` drops note `at`, so hub note seconds are tier B via the brief and never re-measured in this clone | 2026-12-13 | tool (within 60d) |
| S8 | `superleader/landing_process.py:347` (read at HEAD `aa0879d` this run): the landing pass whose `RowResult` carries row/branch/sha fields but no timestamp, which rule 2 extends | 2026-12-13 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py:1-8` (read at HEAD this run): the 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-13 | tool (within 60d) |
| S10 | This worktree's pre-existing unstaged `opencode.json` harness edit (provider/model seat configuration, observed at claim time): never staged by this row, per this seat's standing CHECK note | 2026-12-13 | tool (within 60d) |

Ten dated sources; tool sources S1-S5, S7-S10 are within 60 days of
2026-12-13, method source S6 within 2 years. Hub note seconds
(SEEN+READY, LANDED, probes) are brief tier B (S1); the claim/pulse
second for this seat and the hub READY second of git37
are NIC in this brief and are never interpolated. Nothing hub-side
was re-measured in this clone and no number above rests on an
invented timestamp.

## Risks

- Every hub second in this study is brief tier B; the 2074 s is
  arithmetic on two stated seconds, not a replay. If a hub export
  disagrees with the 04:46:59Z flip or the 04:12:25Z READY, F3 and
  rule 2 must be re-issued, not patched.
- The subject SEEN second is combined with READY and the claim/pulse
  second is NIC, so the 911 s filed->READY leg is a pooled interval,
  not a measured work time (F2, F6).
- n=9 stated READYs inside a 10-seat sweep. The READY-FIFO reading
  (36/0/0) rests on 9 READY seconds from one brief; the cohort
  medians are over the same 9. All are reported as such, and the 1
  READY-NIC seat is excluded from every READY series, never
  imputed (F8).
- The lag identity (360-179 = 236-55) is endpoint arithmetic under
  order-preserving clocks; the interior lag series is measured, not
  assumed, and its early bump (F5) is not a replay of the lander's
  internals — the queue term is measured from stated seconds, not
  read from the lander's queue file (that file is hub-side and absent
  here).
- Builder-tip evidence for the subject is unresolvable at this
  freeze (F2, row 9): first-try (F4) therefore rests on the brief
  negative and the in-blob suite line alone, a weaker base than
  wave256's three-way blob check provided.
- Other-open-row states (scoped landed >=1239, cycle259, open >=50
  target, fill25's 25 rows not in this wave) are brief tier B at the
  04:52:22Z probe; the git-visible sweep is the only later work
  this audit read.

## FILES

studies/git30-wave259b-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave259b-landing-1212.md`
  — red first (exit 2, no file, measured 2026-12-13T05:05:04Z), green
  count carried on the READY note below (floor >= 5); the count is
  re-measured after every restatement of that note, since the note
  itself carries dated lines.
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave259b-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Full suite: `python3 -m pytest -q` — last line carried on the READY
  note. This row adds no code; the count is measured on the committed
  state by the checker sub-agent and reported on the READY note.
- `git status --porcelain` — before commit shows only this studies
  file added plus the pre-existing unstaged harness `opencode.json`
  edit, which is not this row's; every commit this row made touches
  this one studies file only (`git show --stat`, per commit).

## READY

READY: branch `burst/t_261213045502efdf77`; evidence commit: the first
commit that adds this file — its sha is recorded on the line below
after the commit, and on the row note (the supervisor pushes). One
new file: `studies/git30-wave259b-landing-1212.md`.

- Evidence commit:
  `75f767e65fd2c5deace3d4c33e333221d50e0e61` (first commit adding this
  file; the final commit re-states this READY line only)

CHECK output (measured 2026-12-13, re-run after this restatement):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave259b-landing-1212.md` = 38 (exit 0,
floor >= 5, re-measured after this restatement); freshness
`python3 tools/study_freshness_check.py
studies/git30-wave259b-landing-1212.md` = exit 0, `dated=16
oldest=2026-12-10 reference=2026-12-13`; full suite
`python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed
in 138.25s (0:02:18)` (exit 0, checker sub-agent run on the committed
state at evidence commit `75f767e`). `git status --porcelain` before
commit showed only this studies file added plus the pre-existing
unstaged harness `opencode.json` edit, never staged by this row;
every commit this row made touches this one studies file only.
