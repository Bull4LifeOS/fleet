# git31 wave206 landing: subject row t_261212143655ccb723 done 17:14:26Z — a 213 s commit->note inside a 110 s burst whose note window ran at 0.45x its commits, a lag band re-widened to 60 s one cut after 14 s, a 5h22m filing span drained in completion order (FIFO and LIFO both false), and READY->LANDED still a bound [213, 9451] s on the ninth consecutive cut

Slug: `git31-wave206-landing-1212` · Study date: 2026-12-12 · Seat: git31 ·
This row: `t_261212172213833f54` (SL-GOAL fill17, cycle206 replacements: study
git31-wave206-landing-1212, seat git31) · Audited row: `t_261212143655ccb723`
(SL-GOAL fill12, cycle191 replacements: study git31-wave191-landing-1212, seat
git31; done 2026-12-12T17:14:26Z per this row's fill17 brief) · Landed sha:
`334e33a225388d01da1cf1fef2f9fc8dc1dc2f71` (git-measured) · LANDED note:
2026-12-12T17:14:26Z (brief-relayed).
FILES: studies/git31-wave206-landing-1212.md (new; this file only).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (measured 2026-12-12T18:40:01Z: `git status --porcelain` shows
` M opencode.json`, present before this row's first edit). It is not row work,
is left untouched, and is not staged or committed by this row — the same
in-tree precedent the seat's last three cuts recorded
(`studies/git31-wave191-landing-1212.md` CHECK section,
`studies/git12-wave208-landing-1212.md` Scope note). After this row's commits
the branch diff vs base lists exactly one path, this file.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the
file is absent in this checkout (measured 2026-12-12T18:40:01Z: `ls tools/`
holds `study_freshness_check.py` only; the same absence is recorded in-tree at
`tests/test_fill23_claim_to_land_1210.py:85` and
`tests/test_help_expansion_grounds_1210.py:113`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of seat git31's row
  `t_261212143655ccb723` (LANDED note 2026-12-12T17:14:26Z, the 7th of the 17
  allocated flips in the 19-row wave206 window 17:14:03Z-17:14:53Z): its note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), the
  READY->LANDED latency or an honest bound, first-try vs FIX-rounds, the chunk
  it landed inside, >=5 dated sources, and a ranked fleet lesson with the
  do-first rule first. One new file only, this slug; no code, no other study
  touched, no number invented.
- **BEST:** extend, do not rebuild. The two-clock method, the squash three-way
  test (ancestor + blob + empty diff), the bracketed-latency rule, the tiered
  evidence table, the chunk replay with both spans and the per-step lag
  identity, the scored ranked rules and the n/p refusal of unpublished hub legs
  are proven for this seat across the wave27/28/32/35/38/39/175/191 cuts
  (`studies/git31-wave191-landing-1212.md` is the immediate predecessor and its
  method is reused cell for cell). What is new here and owned by this file:
  (1) the largest burst-landing cohort yet measured for this seat — 19 commits
  replayed with 17 brief-paired notes, including 2 non-study rule commits;
  (2) the note window/commit window ratio at its series extreme (0.45x against
  wave175's 2.05x and wave191's 0.85x) and a lag band that re-widened to 60 s
  one cut after 14 s, which retires the "the lander is converging" reading;
  (3) the wave's filing-age structure measured chunk-wide (nine filing cohorts,
  ages 666-20017 s, a 30.1x spread) with FIFO and LIFO both falsified, so the
  drain order is completion order;
  (4) the seat-zero cycle decomposed end to end with two cuts now agreeing on
  ~2h38m row service (9451 s here, 9528 s in the wave191 cut);
  (5) the ninth-cut re-measurement of the standing READY-`at` censor, including
  that `notes_of` still drops the field at this freeze.
- **DATA:** measured 2026-12-12 in this checkout at HEAD `030eacfa` (committer
  2026-12-12T18:11:18Z, an ancestor of `origin/main` `49c87dfd`, committer
  2026-12-12T18:15:59Z); this file's own reads freeze at 2026-12-12T18:40:01Z
  (`date -u`). In-clone clocks (git-measured): committer times, subjects,
  parents, children, per-file stats and blob equality for the 19 wave commits
  (`110cb07..6ff5f36`, `git rev-list --count` = 19), the boundary feeds
  `1fd5ca5` (17:00:48Z) and `f50c8411` (17:25:12Z), the landed `334e33a` and
  HEAD; a negative `git cat-file -t` for the payload's READY sha `8186ef6`;
  chunk-wide slug resolution (17/17 study files exist at HEAD); a re-run of the
  payload's own named CHECK commands. Row-id filing clocks are decodes of the
  ids themselves (derived; the method validated in-tree at
  `tests/test_fill23_claim_to_land_1210.py:147`). Brief clocks (brief-relayed,
  labelled throughout, never invented): the 19-row window 17:14:03Z-17:14:53Z,
  the 17 allocated done seconds, the 17:21:00Z probe with OPEN=0 for each
  allocated seat, scoped landed >=901, and the other-open-rows lines. Hub
  claim/SEEN/READY notes are published nowhere in this clone: no `.superleader/`
  directory and no `.jsonl` event log (`find`, measured this run); they are
  refused as not-published, never estimated. Every derived value was recomputed
  this session with stdlib `datetime` subtraction and is labelled derived.
- **PLAN:** (1) stand-down check (done below, before the first body line);
  (2) replay the 19-commit chunk from git (parent/child contiguity, boundary
  closure, composition, blob identity, ancestry); (3) pair the 17 allocated
  LANDED notes to the commits and compute per-row lags, both spans, the flush
  tail, the gap medians and the per-step identity; (4) decode all 19 row ids for
  filing times and measure the age structure (FIFO/LIFO falsification);
  (5) decompose the seat-zero cycle end to end from the two clocks that exist;
  (6) bound READY->LANDED, never invent it; (7) re-run the payload's own CHECK
  block against the landed blob; (8) rank the lessons with a named winner and a
  first executable step; (9) the checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite and each DONE-10/10 line is held against
  its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries
  the audited row id + timestamps + landed sha with provenance per cell and
  freeze times; the wave table pairs 17/17 allocated notes with a per-step
  identity measured on all 14 measurable pairs; the age structure is
  chunk-wide (n=19); >=5 dated sources inside class thresholds (15 carried);
  ranked rules >=4 scored with a winner and a first executable step; the
  READY->LANDED leg is a bound, not a point; the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave206-landing-1212.md`
  carries its measured count (>= 5) on the READY line; the freshness tool exits
  0 with no STALE line; the full suite is green with its pass count on the
  RESULT line; `git status` shows only this one studies file added by this row
  (the pre-existing harness `opencode.json` edit untouched, per the Scope note).

Stand-down (done-when 0), measured 2026-12-12T18:40:01Z before the first body
line: `studies/git31-wave206-landing-1212.md` does not exist (`ls` exits 2),
`git log --all -- studies/git31-wave206-landing-1212.md` returns 0 commits, a
worktree glob for `*wave206*` returns 0 files, and `git log --all --grep
t_261212172213833f54` returns 0 commits — no sibling row landed this slug or
this row first, so nothing is stood down and this row writes it.

## Question

Seat git31's subject row `t_261212143655ccb723` was flipped done at
2026-12-12T17:14:26Z on the hub-note clock — the 7th of the 17 allocated flips
this brief relays, inside the 19-row window 17:14:03Z-17:14:53Z that zeroed the
seventeen allocated seats (OPEN=0 at the 17:21:00Z probe). Its landed commit
`334e33a` carries committer time 2026-12-12T17:10:53Z. Which clock was this row
actually on, how tight is the commit->note lag inside this chunk, is the landed
content the content at HEAD, how long was READY->LANDED when the READY sha
itself is not in this clone, was it first-try, what does the seat-zero cycle
decompose into, and what single fleet lesson should a leader act on first?
Answer the stamps force: the landing is on main, an ancestor of HEAD,
squash-equivalent and blob-identical at HEAD (F1); the commit->note lag is
213 s for this row inside an allocated band of 184-244 s (n=17, median 210 s,
mean 207.18 s, spread 60 s) that re-widened one cut after narrowing to 14 s,
with the note window at 0.45x the commit window — the series extreme (F2); the
per-step identity lag-step = note gap - commit gap holds on all 14 measurable
consecutive pairs (F2); READY->LANDED is boundable only, [213, 9451] s, the
ninth consecutive cut with the same censor while `notes_of` still drops `at`
(F3); the flush tail drifted 111 s -> 115 s -> 134 s across the seat's last
three cuts (F4); first-try holds in evidence and the payload's own CHECK block
survives a re-run (F5); the seat-zero cycle is 94.68% row service with two
cuts agreeing on ~2h38m (F6); the wave drained in completion order across a
5h22m filing span with FIFO and LIFO both false (F7); and the cohort context
is kept out of the subject's evidence (F8).

Definitions (provenance per value: **git-measured** = commit objects read this
session; **brief-relayed** = this row's fill17 brief or a landed study quoting
it, the hub board is not in this clone; **derived** = row-id first 12 digits as
YYMMDDHHMMSS UTC or stdlib `datetime` subtraction; **not-published (n/p)** =
searched for, absent, never interpolated):

- **LANDED note** = the hub `done_at` clock the brief quotes for the row.
  **Committer clock** = the `git log` committer time of that sha. They are
  different clocks; a subtraction across them is derived and read as an offset,
  never as a seat leg.
- **commit->note lag** = LANDED-note clock minus committer clock of the landed
  sha (derived, mixed clocks labelled).
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  The READY clock is n/p for this row, so this file reports a bracket, not a
  point.
- **First-try** = no FIX note / FIX->todo flip before landing, evidenced by
  (a) the brief's FIX/blocked lists and (b) a negative in-clone search for a
  second commit naming the row.
- **Row service** = LANDED-note clock minus the row-id filing decode: the
  filed->landed leg, the part of the seat cycle the seat spends owning the row.
- **Seat-zero cycle** = the gap between a seat's consecutive LANDED notes,
  decomposed into idle-at-probe + refill reaction + row service.
- **Flush tail** = the chunk's last commit -> its first flip (committer ->
  LANDED note); **first->first flip** = the chunk's first commit -> its first
  flip, which equals the cohort max lag in every measured cut.

## Prior work read first (dated; read in this clone this run)

1. `studies/git31-wave191-landing-1212.md` (git31, 2026-12-12; landed as
   `334e33a`, +493, the audited payload) — the immediate predecessor and the
   primary artefact: its two-clock method, its E-table with the 14:28:04Z and
   14:35:58Z brief clocks used here for the seat cycle, its 155 s lag inside
   the 153-167 s band (n=13), its flush tail 115 s, its [155, 9528] s
   READY->LANDED bracket and its rank-1 lesson (`notes_of` drops `at`). This
   file audits the landing of that payload; it does not re-derive its content.
2. `studies/git31-wave175-landing-1212.md` (git31, 2026-12-12) — the prior cut:
   band 171-234 s (n=23, median 194 s, mean 201.61 s), commit span 60 s vs
   note span 123 s (2.05x), flush tail 111 s, slug resolution 0/20,
   READY->LANDED bounded <=4137 s. Reused as the series' wide-band and
   inverted-span baseline.
3. `studies/git31-wave38-landing-1212.md:52-56`,
   `studies/git31-wave35-landing-1212.md:53-57,73`,
   `studies/git31-wave32-landing-1212.md:48-52,163`,
   `studies/git31-wave28-landing-1212.md:64,74` (git31, 2026-12-12) — the seat's
   commit->flip series 250/229/150/216/212 s, extended here with 213 s.
4. `studies/git31-wave39-landing-1212.md:70-96` (git31, 2026-12-12) — the
   hub-only cut: no wave39 commit in any ref, so no squash test; its tier
   scheme is reused. The READY-`at` censor series for this seat starts here
   (wave27/28/32/35/38/39/175/191/wave206 = nine cuts).
5. `studies/git7-wave196-landing-1212.md` (git7, 2026-12-12) — the contrast
   cut: the brief relayed SEEN+READY 15:21:04Z + sha, so READY->LANDED was a
   434 s point split 307 s lander wait + 127 s note flush. Reused as the
   proof that one relayed field converts a bracket into a point.
6. `studies/git1-double-landing-1212.md` (git1, 2026-12-12) — the committer
   clock kept apart from the board `done_at`; reused for the two-clock rule.
7. `studies/git12-wave208-landing-1212.md` (git12, 2026-12-12; this worktree's
   HEAD `030eacf`, committer 18:11:18Z) — the sibling seat's newest cut: its
   artefact-as-check re-run (claimed 110/13/placeholder against measured
   60/14/placeholder), its 97.28% service cycle and its Scope-note precedent
   for `opencode.json`. Reused as the grading contrast for F5.
8. `superleader/land_gate.py:110-160` (read 2026-12-12) — `decide` holds on no
   READY, a FIX after the newest READY, a READY sha not prefixing the branch
   head, or no SEEN before the READY; it never inspects the note's CHECK text.
   Reused for what the gate can and cannot see.
9. `burst/supervisor.py:102-106` (read 2026-12-12) — `notes_of` builds
   `{by, note}` and drops the `at` field; re-measured at this freeze, the
   standing blocker behind F3. Reused to grade the censor as still open.
10. `tests/test_fill23_claim_to_land_1210.py:147` (2026-12-10 file date; read
    2026-12-12) — the row-id first-12-digits YYMMDDHHMMSS UTC filing decode.
    Reused for every derived filing clock.
11. `tools/study_freshness_check.py:1-8,30,73-78` (read 2026-12-12) — dated
    source classes (tool 60 days, method 2 years) and the
    `dated=<n> oldest=<date> reference=<date>` summary. Reused for the source
    table and every freshness claim.
12. `tests/test_fill23_claim_to_land_1210.py:85` and
    `tests/test_help_expansion_grounds_1210.py:113` (read 2026-12-12) — the
    in-tree records that `tools/test_study_door.py` is absent and the embedded
    STUDY note is the FIRST-GO record. Reused for this note's placement.

## Freeze times (stated once, never pooled)

- Wave window 2026-12-12T17:14:03Z-17:14:53Z (19 rows, brief-relayed); 17
  allocations carry per-seat done seconds (brief-relayed); git5's row
  `t_261212134748fec553` and git29's row `t_26121213475988846a` landed inside
  the commit chunk but are not allocated in this brief, so their notes are n/p.
- Leader probe 2026-12-12T17:21:00Z, OPEN=0 for each allocated seat
  (brief-relayed).
- Audited row: filed 2026-12-12T14:36:55Z (derived); landed commit committer
  2026-12-12T17:10:53Z (git-measured); LANDED note 2026-12-12T17:14:26Z
  (brief-relayed).
- Seat cycle bounds: prior LANDED note 2026-12-12T14:28:04Z and prior probe
  2026-12-12T14:35:58Z (both brief-relayed, quoted by the audited payload);
  prior refill row filed 2026-12-12T14:36:55Z (derived, the audited row itself).
- This refill row filed 2026-12-12T17:22:13Z (derived, row-id
  `t_261212172213833f54`), 73 s after the probe.
- Git reads at HEAD `030eacfa` (committer 2026-12-12T18:11:18Z, git-measured;
  `origin/main` is `49c87dfd`, committer 2026-12-12T18:15:59Z, and HEAD is its
  ancestor); this file's own reads freeze at 2026-12-12T18:40:01Z
  (git-measured, `date -u`).
- Cycle206 context (brief-relayed, context only): scoped landed >=901; 1 READY
  row (git1) still awaits verdict; 7 BURST rows claimed with mirror-404;
  7 HELP7-released rows todo unclaimed.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row `t_261212143655ccb723`, seat git31) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding `261212143655`) | 2026-12-12T14:36:55Z | derived (id decode; method `tests/test_fill23_claim_to_land_1210.py:147`; corroborated by the payload's own E-table row 10) |
| E2 | Claim note | n/p | no `.superleader/` board state and no `.jsonl` event log in this clone (`find`, measured this run) |
| E3 | SEEN note | n/p (instant); existence gate-coded | `superleader/land_gate.py:110-160` requires a SEEN before the newest READY; its instant is published nowhere in this clone |
| E4 | READY (at/by/sha) | branch + sha named inside the payload: `burst/t_261212143655ccb723` @ `8186ef6...`; the sha object is absent from every ref (`git cat-file -t` -> `fatal: Not a valid object name`, measured at freeze); at/by n/p | `studies/git31-wave191-landing-1212.md` READY section; `burst/supervisor.py:102-106` drops `at` |
| E5 | STUDY note (FIRST-GO) embedded in the landed payload | written before its first edit, per its own lines 35-95 | git-measured (payload text at blob `f92f4e56`) |
| E6 | Payload's own READY/CHECK block claims: brief CHECK `61`; freshness `dated=16 oldest=2026-12-10 reference=2026-12-12`; suite `5093 passed, 4 skipped, 312 xfailed` | claims: 61 / dated=16 / that suite line | git-measured (payload CHECK + READY sections) + re-run at freeze (E15) |
| E7 | Landed commit `334e33a225388d01da1cf1fef2f9fc8dc1dc2f71` | committer 2026-12-12T17:10:53Z; single parent `42a2d59` (git17, 17:10:49Z); child `a751192` (git37, 17:11:02Z); 1 file, +493 (`studies/git31-wave191-landing-1212.md`) | git-measured (`git show --stat`, `rev-list --children`) |
| E8 | LANDED note sha/at | sha `334e33a...` (git-measured, E7); at 2026-12-12T17:14:26Z | sha: git; at: brief-relayed (fill17 allocation) |
| E9 | Wave position | #9 of 19 commits; #7 of 17 paired notes; predecessor gap 4 s, successor gap 5 s | git-measured (`git rev-list` replay) |
| E10 | Seat state after landing | OPEN=0 at probe 2026-12-12T17:21:00Z, 394 s after E8 | brief-relayed (fill17 brief, Intent) |
| E11 | Seat's prior LANDED note (row `t_261212114916b81898`, the wave175 study) | 2026-12-12T14:28:04Z | brief-relayed, quoted by the audited payload (its header line 5 and E-table row 5) |
| E12 | Seat's prior probe OPEN=0 | 2026-12-12T14:35:58Z, 474 s after E11 | brief-relayed, quoted by the payload (its Freeze-times section) |
| E13 | This refill row filed | 2026-12-12T17:22:13Z, 73 s after E10 | derived (row-id `261212172213` decode) |
| E14 | Repo freeze | HEAD `030eacfa` = `030eacfa6baa5e4884bae707c080c9df1c6fc391`, committer 2026-12-12T18:11:18Z; `origin/main` `49c87dfd`, committer 18:15:59Z; E7's sha is an ancestor of HEAD (`merge-base --is-ancestor` exit 0) | git-measured |
| E15 | Chunk boundaries | parent of position 1 is `1fd5ca5` (17:00:48Z, `Feed: 2 planned briefs filed as board rows, 1 dropped`); child of position 19 is `f50c8411` (17:25:12Z, git30-wave192, row `t_261212145101341e9e`) | git-measured |
| E16 | Blob identity at freeze | `334e33a:studies/git31-wave191-landing-1212.md` and `HEAD:studies/git31-wave191-landing-1212.md` are both blob `f92f4e5659a848e87624e805a73fc2dd98fb9537` | git-measured (`git rev-parse` both refs) |

Note-chain summary for the audited row: filed 14:36:55Z (E1, derived) ->
claim/SEEN n/p (E2/E3) -> READY branch+sha named in the payload but the sha
object absent and its instant n/p (E4) -> landed commit 17:10:53Z (E7,
git-measured) -> LANDED note 17:14:26Z (E8). Exactly one link of the chain is
brief-relayed, one is text-only, and two are not published in this clone; the
rest is git-measured.

## Stage durations (stdlib `datetime` from E1, E7-E13; all derived)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> commit | 14:36:55Z -> 17:10:53Z | 9238 s = 2h33m58s | derived (derived start) |
| commit -> LANDED note | 17:10:53Z -> 17:14:26Z | **213 s** | derived (git + brief) |
| LANDED note -> probe | 17:14:26Z -> 17:21:00Z | 394 s | derived (brief + brief) |
| probe -> this row filed | 17:21:00Z -> 17:22:13Z | 73 s | derived (brief + derived) |
| **filed -> LANDED (row service)** | 14:36:55Z -> 17:14:26Z | **9451 s = 2h37m31s** | derived |
| **READY -> LANDED note** | READY in [14:36:55Z, 17:10:53Z] -> 17:14:26Z | **bracket [213, 9451] s** | derived (E4 + code order: the squash postdates READY, READY postdates filing) |
| prior LANDED -> prior probe | 14:28:04Z -> 14:35:58Z | 474 s | derived (brief + brief) |
| prior probe -> prior refill filed | 14:35:58Z -> 14:36:55Z | 57 s | derived (brief + derived) |
| **seat cycle (prior LANDED -> this LANDED)** | 14:28:04Z -> 17:14:26Z | **9982 s = 2h46m22s** | derived (brief + brief) |

The service identity: 474 s (idle-at-probe) + 57 s (refill reaction) + 9451 s
(row service) = 9982 s exactly. Shares: 4.75% / 0.57% / **94.68%**. The
wave191 cut measured the same seat at 474 s + 57 s + 9528 s: the idle and
refill legs repeat to the second, and the two service legs sit 77 s apart.

## Wave table — 19 commits (git-measured) joined to the 17 allocated LANDED notes (brief-relayed)

The chain is parent-contiguous from `110cb07` to `6ff5f36` (`git rev-list
--count 110cb07^..6ff5f36` = 19) and boundary-closed in the clone (E15).
Composition: 17 `SL-GOAL study` commits (one studies file each, all additions)
and 2 rule commits (git8's SL-C restart-midturn, skills file, 6/6; git9's SL-A
free-check price, skills file, 8/8). 17 of 19 are allocated in this brief; git5
and git29 are not, so their notes are n/p. Every subject carries a row id, and
all 17 study-commit subject slugs resolve to the exact `studies/<slug>.md`
path that exists at HEAD (0 missing; contrast 0/20 in the wave175 chunk, Prior
work 2).

| Pos | Seat | Sha (7) | Commit (G) | Filed (D) | Age at commit | LANDED note (B) | commit->note | filed->note |
|---:|---|---|---|---|---|---|---:|---:|
| 1 | git33 | `110cb07` | 17:09:59Z | 11:49:20Z | 19239 s (5h20m39s) | 17:14:03Z | 244 s | 19483 s (5h24m43s) |
| 2 | git5 | `d5a2a32` | 17:10:24Z | 13:47:48Z | 12156 s (3h22m36s) | n/p in this brief | — | — |
| 3 | git35 | `e773421` | 17:10:29Z | 13:48:03Z | 12146 s (3h22m26s) | 17:14:09Z | 220 s | 12366 s (3h26m06s) |
| 4 | git44 | `e52b0c2` | 17:10:35Z | 13:48:09Z | 12146 s (3h22m26s) | 17:14:11Z | 216 s | 12362 s (3h26m02s) |
| 5 | git23 | `5003bf2` | 17:10:39Z | 13:47:54Z | 12165 s (3h22m45s) | 17:14:14Z | 215 s | 12380 s (3h26m20s) |
| 6 | git29 | `19572f1` | 17:10:43Z | 13:47:59Z | 12164 s (3h22m44s) | n/p in this brief | — | — |
| 7 | git39 | `5666ee5` | 17:10:46Z | 14:37:00Z | 9226 s (2h33m46s) | 17:14:22Z | 216 s | 9442 s (2h37m22s) |
| 8 | git17 | `42a2d59` | 17:10:49Z | 13:47:53Z | 12176 s (3h22m56s) | 17:14:24Z | 215 s | 12391 s (3h26m31s) |
| **9** | **git31 (audited)** | **`334e33a`** | **17:10:53Z** | **14:36:55Z** | **9238 s (2h33m58s)** | **17:14:26Z** | **213 s** | **9451 s (2h37m31s)** |
| 10 | git42 | `16303ce` | 17:10:58Z | 12:02:16Z | 18522 s (5h08m42s) | 17:14:29Z | 211 s | 18733 s (5h12m13s) |
| 11 | git37 | `a751192` | 17:11:02Z | 14:36:58Z | 9244 s (2h34m04s) | 17:14:31Z | 209 s | 9453 s (2h37m33s) |
| 12 | git8 | `e86303c` | 17:11:04Z | 16:45:45Z | 1519 s (25m19s) | 17:14:34Z | 210 s | 1729 s (28m49s) |
| 13 | git38 | `7fc2774` | 17:11:13Z | 13:48:04Z | 12189 s (3h23m09s) | 17:14:37Z | 204 s | 12393 s (3h26m33s) |
| 14 | git26 | `e98ef91` | 17:11:21Z | 13:47:58Z | 12203 s (3h23m23s) | 17:14:40Z | 199 s | 12402 s (3h26m42s) |
| 15 | git18 | `a95762c` | 17:11:25Z | 14:36:51Z | 9274 s (2h34m34s) | 17:14:42Z | 197 s | 9471 s (2h37m51s) |
| 16 | git7 | `70dbbeb` | 17:11:31Z | 15:48:02Z | 5009 s (1h23m29s) | 17:14:45Z | 194 s | 5203 s (1h26m43s) |
| 17 | git10 | `610f1eb` | 17:11:39Z | 14:50:58Z | 8441 s (2h20m41s) | 17:14:48Z | 189 s | 8630 s (2h23m50s) |
| 18 | git24 | `a487ff9` | 17:11:44Z | 11:38:07Z | 20017 s (5h33m37s) | 17:14:50Z | 186 s | 20203 s (5h36m43s) |
| 19 | git9 | `6ff5f36` | 17:11:49Z | 17:00:43Z | 666 s (11m06s) | 17:14:53Z | 184 s | 850 s (14m10s) |

Derived wave numbers (all stdlib, this run): commit span 110 s (17:09:59Z-
17:11:49Z; 18 gaps, 2-25 s, median 5 s); paired note span 50 s (17:14:03Z-
17:14:53Z; 16 gaps, median 3 s, the two steps through the n/p rows being 6 s
and 8 s); note span / commit span = **0.45x**. Flush tail (last commit -> first
flip) 134 s; first commit -> first flip 244 s (= the cohort max lag, the same
shape as wave175's 171 s and wave191's 167 s). Lag band (n=17): 184-244 s,
spread 60 s, median 210 s, mean 207.18 s; the lags in commit order are 244,
220, 216, 215, 216, 215, 213, 211, 209, 210, 204, 199, 197, 194, 189, 186,
184 s — a net -60 s with exactly two +1 s upticks (git39->git17, git37->git8).
Note order equals commit order on all 17 paired rows: no inversion is
observable among the paired rows, so the wave drained in commit order. Filing
times span 11:38:07Z-17:00:43Z (19356 s = 5h22m36s) across nine cohorts
(11:38Z, 11:49Z, 12:02Z, 13:47Z x6, 14:36Z x4, 14:50Z, 15:48Z, 16:45Z,
17:00Z); ages at commit 666-20017 s, a 30.1x spread.

## Findings

**F1 — Identity and squash equivalence are measured three ways, chunk-wide
(E7/E14/E16, wave table).** The landed sha `334e33a` is on main's first-parent
line between git17's `42a2d59` and git37's `a751192`, is an ancestor of HEAD
`030eacfa` (`merge-base --is-ancestor` exit 0), adds exactly one file (+493,
the wave191 study), and its blob `f92f4e56` is byte-identical at the commit and
at HEAD. The study at HEAD is the study that landed. Chunk-wide: all 17
study-commit subject slugs resolve to real paths at HEAD (0 missing) and 19/19
subjects carry a row id. After a squash the row id is the join key and the blob
is the content key; the slug stays a hint (0/20 resolved in the wave175 chunk).

**F2 — The note window ran at 0.45x the commit window, and the lag band
re-widened to 60 s one cut after 14 s (wave table).** Commit span 110 s
against a paired note span of 50 s is the deepest span inversion in this seat's
series: wave175 measured 60 s of commits against 123 s of notes (2.05x),
wave191 52 s against 44 s (0.85x), this cut 110 s against 50 s (0.45x). The
band re-widened with it: 171-234 s (spread 63) -> 153-167 s (spread 14) ->
184-244 s (spread 60); mean 201.61 s -> 158.15 s -> 207.18 s. The wave191
reading that the lander "got faster per row and more uniform" does not
survive this cut. The per-row lags decline structurally, not by reordering:
the identity lag-step = note gap - commit gap holds on all 14 measurable
consecutive pairs (the 4 unmeasurable steps are exactly the two that touch the
n/p rows), e.g. git8->git38: 3 s - 9 s = the -6 s step; git37->git8: 3 s - 2 s
= the +1 s uptick. The audited row's 213 s is 5th of the seat's eight-cut series
ordered fastest first (150, 155, 191, 212, 213, 216, 229, 250 s) — back at the
series median, not a new best.

**F3 — READY->LANDED is boundable only: bracket [213, 9451] s, ninth
consecutive cut, blocker unchanged (E4, stage table).** The payload's READY
section names branch `burst/t_261212143655ccb723` and sha `8186ef6...`, but
that object is absent from every ref of this clone (re-measured at this
freeze: `git cat-file -t` -> `fatal: Not a valid object name`), and
`notes_of` drops the note's `at` (`burst/supervisor.py:102-106`, re-read at
this freeze), so no hub second exists for the READY anywhere in the clone or
the brief. Code order gives the bracket: the squash postdates READY, so
READY->LANDED >= commit->note = 213 s; READY postdates filing, so it is
<= filed->note = 9451 s. The bracket bottom rose 58 s while the top fell 77 s
since the last cut ([155, 9528] s): the leg is not closing on its own, and its
width (9238 s) is 43x its own lower bound — the same leg is either ~3.5 min or
~2.6 h and nothing in the record says which. The contrast remains git7's
wave196 cut, where the brief relayed SEEN+READY 15:21:04Z + sha and the leg
became a 434 s point split 307 s lander wait + 127 s note flush: one field is
the whole difference. That field is also the only way to attribute F4's drift.

**F4 — The flush tail is drifting up: 111 s -> 115 s -> 134 s across the
seat's last three cuts (wave table).** Last commit -> first flip was 111 s in
wave175, 115 s in wave191 and 134 s here — the largest tail measured for this
seat, and it breaks the "stable ~111-115 s property of the lander" reading the
wave191 cut recorded. First commit -> first flip rose the same way (171 s ->
167 s -> 244 s). Cause not published: the lander's queue depth at burst end and
its per-row drain cost are both invisible without the READY `at` (F3). What is
certain: all 19 commits were in before the first flip, and the note stream then
drained 17 known flips in 50 s at a 3 s median.

**F5 — First-try in evidence, and the landed artefact's own record survives a
re-run (E4/E6/E15).** Exactly one commit on the main line names the row
(`git log --all --grep t_261212143655ccb723` returns only `334e33a`), the brief
names no FIX round for this row (its FIX/blocked lines name other rows), and
the payload carries a STUDY note and no FIX text. So first-try-in-evidence.
Unlike the wave208 sibling's audited artefact — whose READY block claimed 110
against a measured 60, `dated=13` against 14 and a literal
`PASS_LINE_PLACEHOLDER` (`studies/git12-wave208-landing-1212.md` E5/E15) —
this payload's block re-runs true at the freeze: brief CHECK 61 (claimed 61),
freshness `dated=16 oldest=2026-12-10 reference=2026-12-12` exit 0 (claimed),
suite line `5093 passed, 4 skipped, 312 xfailed` (the current tree re-runs the
same counts, CHECK section). Its defect is the missing READY object (F3), not a
fabricated record — and `land_gate.decide` cannot see either defect, because it
never inspects the note's CHECK text (Prior work 8).

**F6 — The seat-zero cycle is 94.68% row service, and two cuts now agree on
~2h38m (E1/E8/E10-E13, stage table).** The gap between this seat's consecutive
LANDED notes is 9982 s, decomposing exactly into 474 s idle-at-probe + 57 s
refill reaction + 9451 s service. The previous cut measured 474 s + 57 s +
9528 s for the same seat: idle-at-probe and refill repeat to the second, and
the two service legs sit 77 s apart (2h37m31s vs 2h38m48s). A replacement row
filed within a minute of the zero probe lands ~2h38m later, so the seat is open
only for the ~470-530 s before its next row exists; the refill path (57 s and
73 s in the two cuts) is already sub-quarter-minute and is not the lever. This
cut's own refill — this row, filed 17:22:13Z, 73 s after the 17:21:00Z probe —
had served 4648 s (1h17m28s) at the freeze with no commit yet: the service leg
is live and still the largest term of the cycle.

**F7 — The wave drained in completion order across a 5h22m filing span; FIFO
and LIFO are both false (wave table).** Nine filing cohorts produced ages at
commit from 666 s (git9, a fresh fill) to 20017 s (git24, deep backlog), a
30.1x spread inside one 50 s note window. git24, the earliest-filed row of the
19, landed 18th of 19 commits and 16th of 17 paired notes; git9, the
latest-filed, landed last. Note order equals commit order on all 17 paired
rows, so the ordering variable is the agents' completion order — the wave
carries zero filing-age information, and the longest-waiting seat is not the
first freed. Because the wave mixed 5h33m of backlog with 11m of fresh fill,
its 184-244 s band is a drain shape: quoting it as a fresh-fill latency (or
pooling it with wave191's 153-167 s) misreads both waves.

**F8 — Cohort context at the freeze, kept out of the subject's evidence.**
Brief-relayed (context only): scoped landed >=901 (cycle206); 1 READY row
(git1) still awaits verdict; 7 BURST rows claimed with mirror-404 (mirrors
arrived 17:15:29Z-33Z per the brief's own note, recovery pending); 7
HELP7-released rows todo unclaimed (pickup pending ~3h). Cross-checked at the
freeze 2026-12-12T18:40:01Z (git-measured): git1's only post-wave commit is an
SL-PLAN row (`fd86a4e`, committer 17:25:33Z, row `t_26121215153649f807`) — no
git1 SL-GOAL study commit exists after the wave, consistent with an unlanded
READY row whose identity is n/p in this brief; the wave191 cut's
READY-awaiting row resolved in the same shape (git30-wave192 landed 17:25:12Z,
`f50c8411`, E15). Post-wave the fleet landed 8 further first-parent commits
(1 feed, 3 SL-PLAN round-38 rows, 2 PICKUP-RELEASE code rows, 1 fill3 study,
1 feed) up to HEAD `030eacfa` at 18:11:18Z. Nothing below the evidence table
rests on these cohort facts.

## Ranked fleet lessons (scored; winner first = do first)

Weights, carried from this seat's series for comparability: latency truth 0.40,
measurability 0.30, cost 0.30. Scores 1-5 with the F-finding that justifies
each.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Keep `at` in `notes_of` and carry READY at + sha into the LANDED note and the fill brief's allocation line, so the next cut measures READY->LANDED as a point, not a bracket.** This cut's bracket [213, 9451] s is 43x wide at its own bottom (F3) and the flush-tail drift 111->115->134 s (F4) cannot be attributed — lander wait vs note flush — without it; the wave196 contrast (one relayed field -> a 434 s point split 307+127 s) proves the conversion. The in-repo blocker is still the same one line at this freeze: `notes_of` drops `at` (`burst/supervisor.py:102-106`). Ninth consecutive cut with the censor | 5 | 5 | 5 | **5.00** |
| 2 | **Stamp each cut's own band, both spans and the flush tail; never pool a landing latency across waves.** Three cuts for this seat alone: spreads 63/14/60 s, means 201.61/158.15/207.18 s, tails 111/115/134 s (F2/F4). A pooled "average landing latency" would have called wave191 the new normal one wave before it inverted (F2) | 4 | 5 | 5 | **4.60** |
| 3 | **Read a seat zero as service-shaped: the seat is open only the ~470-530 s before its replacement row exists; do not tune the fill path.** Two cuts agree within 77 s on ~2h38m service (9451 s and 9528 s) while refill is 57 s and 73 s (F6); the live refill had served 4648 s unlanded at the freeze | 3 | 5 | 5 | **4.30** |
| 4 | **Publish the filing age beside every wave row, or land oldest-filed first: the drain order carries no age information.** Measured: 30.1x age spread, completion-order drain, FIFO and LIFO both false, the 5h33m row freed 16th of 17 paired (F7). Whether oldest-first actually raises the open rate is not measured here — the age is derivable from the row id but published nowhere | 4 | 4 | 4 | **4.20** |
| 5 (REJECTED) | **Report a point READY->LANDED latency by reading the READY sha out of the payload's text.** Refuted by F3: the sha object is absent from every ref (re-measured at freeze) and no hub second exists; any point value is invented | 1 | 1 | 5 | **1.90** |

**Winner: rule 1 (5.00).** DO THIS FIRST: as its own builder row (no code in
this study row), make `notes_of` keep the note's `at` beside `by`/`note`
(`burst/supervisor.py:102-106`) — red first: a test builds a row whose events
carry `{'by': 'x', 'at': <iso>, 'data': {'note': 'READY ...'}}` and asserts
`notes_of` keeps `at` (red today, measured 2026-12-12); green once the field
survives. Then the fill brief's allocation line carries `READY at + sha` beside
each done second, exactly as the git7 wave196 brief already did for one row.
Rule 2 owns the reading discipline that stops the next cut from pooling this
0.45x drain band with a fresh-fill band; rule 3 stops the fleet from tuning the
57-73 s refill path; rule 4 is the ordering question the age table opens. Rule
5 is rejected for the ninth cut: bounds only, never a point.

## Sources

Age classes per the brief: tool/data sources within 60 days of 2026-12-12;
method sources within 2 years; proven arithmetic flagged in prose and excluded
from the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's fill17 brief — the 19-row window
  2026-12-12T17:14:03Z-17:14:53Z, the 17 per-seat done seconds (git31
  `t_261212143655ccb723 done 17:14:26Z`), the 17:21:00Z probe with OPEN=0 per
  allocated seat, scoped landed >=901, the 1 READY row (git1), the 7
  mirror-404 BURST rows and the 7 HELP7-released rows — 2026-12-12 — row
  `t_261212172213833f54` brief (hub relay), used in E8-E13 and F8
- S2 (tool): git object reads — committer times, subjects, parents, children,
  per-file stats, the 19-commit replay, blob hashes and equality, the
  `cat-file` negative for `8186ef6`, ancestry of `334e33a` under HEAD, the
  chunk-wide slug resolution — 2026-12-12 — this repo at HEAD `030eacfa`,
  `origin/main` `49c87dfd`
- S3 (tool): the audited landed payload (its READY section naming branch +
  sha `8186ef6...`, its CHECK claims 61 / dated=16 / the suite line, its
  brief-quoted 14:28:04Z and 14:35:58Z clocks, its E-table, its STUDY note) —
  2026-12-12 — `studies/git31-wave191-landing-1212.md`, blob `f92f4e56` at
  `334e33a` = at HEAD
- S4 (tool): this seat's wave175 cut (band 171-234 s n=23 median 194 mean
  201.61, spans 60 s vs 123 s = 2.05x, flush tail 111 s, slugs 0/20,
  READY bound <=4137 s) — 2026-12-12 — `studies/git31-wave175-landing-1212.md`
- S5 (tool): this seat's wave191 cut (155 s lag, band 153-167 s n=13 median 157
  mean 158.15, spans 52 s vs 44 s, flush tail 115 s, slugs 11/11, bracket
  [155, 9528] s, service 9528 s, probe 474 s, refill 57 s) — 2026-12-12 —
  `studies/git31-wave191-landing-1212.md`
- S6 (tool): the contrast cut where the brief relayed SEEN+READY 15:21:04Z +
  sha (READY->LANDED a 434 s point, 307 s lander wait + 127 s note flush) —
  2026-12-12 — `studies/git7-wave196-landing-1212.md`
- S7 (tool): this seat's hub-only cut (tier scheme; no commit, no squash test;
  the start of the nine-cut READY-`at` censor series) — 2026-12-12 —
  `studies/git31-wave39-landing-1212.md:70-96`
- S8 (tool): this seat's lag series 250/229/150/216/212 s — 2026-12-12 —
  `studies/git31-wave38-landing-1212.md:52-56`,
  `studies/git31-wave35-landing-1212.md:53-57,73`,
  `studies/git31-wave32-landing-1212.md:48-52,163`,
  `studies/git31-wave28-landing-1212.md:64,74`
- S9 (tool): two-clock discipline (committer clock kept apart from board
  `done_at`) — 2026-12-12 — `studies/git1-double-landing-1212.md`
- S10 (tool): the sibling seat's newest cut (its artefact re-run 110 vs 60,
  13 vs 14, placeholder; its 97.28% service cycle; its `opencode.json` scope
  precedent) — 2026-12-12 — `studies/git12-wave208-landing-1212.md` (this
  worktree's HEAD `030eacfa`)
- S11 (tool): `notes_of` keeps `{by, note}` and drops `at` — 2026-12-12 (code
  read at freeze) — `burst/supervisor.py:102-106`
- S12 (tool): `land_gate.decide`'s hold set (no READY, FIX after READY, READY
  sha must prefix the head, SEEN before the newest READY; no CHECK-text
  inspection) — 2026-12-12 (code read at freeze) —
  `superleader/land_gate.py:110-160`
- S13 (tool): the study freshness checker's dated-source classes and summary
  format — 2026-12-12 (code read) — `tools/study_freshness_check.py:1-8,30,73-78`
- S14 (method): the row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC)
  — 2026-12-10 — `tests/test_fill23_claim_to_land_1210.py:147`
- S15 (tool): post-wave landings used for the F8 cross-check (git30-wave192
  `f50c8411` 17:25:12Z; git1 SL-PLAN `fd86a4e` 17:25:33Z; feeds, SL-PLAN
  round-38 and PICKUP-RELEASE rows up to HEAD `030eacfa` 18:11:18Z) —
  2026-12-12 — `git log --first-parent`, this repo

Dated sources inside their class: S1-S15 = 15. Interval, median, mean, share
and identity arithmetic over the dated git + brief clocks above is proven math,
flagged here and excluded from that count. Hub claim/SEEN/READY instants, the
board's own note text and the two unallocated done seconds are n/p wherever
graded above; no number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export or a future brief publishes this row's claim/SEEN/READY
  instants, F3's [213, 9451] s bracket becomes a point and F4's tail drift
  splits into lander wait vs note flush; F1, F2, F5, F6, F7 and F8 do not
  depend on it.
- If `notes_of` is changed to keep `at` (rule 1's builder row), the next cut
  re-measures FREELY; if it is still dropping `at`, the tenth cut inherits the
  same censor and this file's rank-1 stands.
- If committer timestamps turn out to be replayed original branch times, the
  parent chain — not the times — is the lander evidence, and the 110 s commit
  span with its 2-25 s gaps is a squash artefact; F2's gap identity and both
  span ratios would then be unreadable, and only the note span would survive.
  F1, F3, F5, F6, F7 and F8 are unaffected.
- If a FIX round for this row surfaces as a second commit naming
  `t_261212143655ccb723` or as a board FIX note, F5's first-try-in-evidence
  weakens and the FIX->READY re-land would show as a new commit.
- If git5's or git29's done seconds are published in a later brief, the band
  becomes n=19, the span ratio gains both rows, and the per-step identity gains
  4 pairs; a newly visible inversion would move F7's "no inversion among the
  paired rows" upward, not down.
- If the 17:21:00Z probe recount shows any allocated seat OPEN>0, the brief's
  zeroing premise fails for that seat and the seat-cycle decomposition for
  git31 would be a no-zero cycle; git31's own OPEN=0 is brief-relayed, not
  recomputed here.
- All LANDED-note clocks are brief-relayed for 2026-12-12; a hub recount at a
  later freeze supersedes the brief cells and every derived value is recomputed,
  not patched.
- If a sibling row lands this slug first (stand-down), this file is the
  stand-down loser and writes nothing more; measured absent at build start
  (2026-12-12T18:40:01Z) and at this freeze.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git31-wave206-landing-1212.md` -> the exact count is carried on the
  READY line below (Done-when 1 requires >= 5; this file carries 15 dated
  sources).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git31-wave206-landing-1212.md` -> exit 0, no STALE line (every dated
  source 2026-12-10..2026-12-12 against reference 2026-12-12).
- Re-run of the audited payload's own CHECK (E6/F5): brief CHECK `61` (claimed
  61); freshness `dated=16 oldest=2026-12-10 reference=2026-12-12`, exit 0
  (claimed); suite line `5093 passed, 4 skipped, 312 xfailed` (the current tree
  re-runs the same counts).
- Landing spot-checks: `334e33a` is an ancestor of HEAD (`merge-base
  --is-ancestor` exit 0); blob `f92f4e5659a848e87624e805a73fc2dd98fb9537`
  identical at `334e33a` and at HEAD; 17/17 study slugs resolve at HEAD (0
  missing); `git rev-list --count 110cb07^..6ff5f36` = 19.
- READY-sha negative: `git cat-file -t 8186ef6` -> `fatal: Not a valid object
  name`; `git branch -a` has no `burst/t_261212143655ccb723`; hence F3's
  bracket.
- Derived-number audit (stdlib, recomputed this freeze): subject
  commit->note 213 s; filed->commit 9238 s; filed->note 9451 s; note->probe
  394 s; probe->this-row 73 s; seat cycle 474+57+9451 = 9982 s, service share
  94.68%; READY bracket [213, 9451] s; commit span 110 s (gaps 2-25 s, median
  5 s), paired note span 50 s (median 3 s), ratio 0.45x; flush tail 134 s;
  first->first flip 244 s; band 184-244 s (n=17, median 210 s, mean 207.18 s,
  spread 60 s); lag steps 244,220,216,215,216,215,213,211,209,210,204,199,197,
  194,189,186,184 s with two +1 s upticks; identity holds on 14/14 measurable
  pairs; filing span 19356 s; ages 666-20017 s (30.1x). All match the tables
  above.
- Cohort cross-check: git1's only post-wave commit is `fd86a4e` (SL-PLAN,
  17:25:33Z); 0 git1 SL-GOAL study commits after the wave; git30-wave192
  landed 17:25:12Z.
- Full suite: see the checker-reported `python3 -m pytest -q` last line carried
  on the RESULT line; the audited payload's own suite line
  (`5093 passed, 4 skipped, 312 xfailed`) re-runs identically on this tree.
- `git status` -> only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note).

## READY note (for row t_261212172213833f54)

READY: branch `burst/t_261212172213833f54`, sha = the first commit carrying
this file complete (`0f845f6`, recorded in this follow-up commit, the
wave35/wave175/wave191 precedent: the line and the sha it names are never the
same object). Only `studies/git31-wave206-landing-1212.md` added by this row.
CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave206-landing-1212.md`
= 73 (>= 5); freshness
`python3 tools/study_freshness_check.py studies/git31-wave206-landing-1212.md`
exit 0 (`dated=18 oldest=2026-12-10 reference=2026-12-12`, no STALE line; 18
date occurrences on 15 source lines); full suite `python3 -m pytest -q` last
line: `5093 passed, 4 skipped, 312 xfailed` (exit 0). Payload re-run: 61 /
dated=16 / the same suite counts.

## Row handoff note (for row t_261212172213833f54)

- STUDY (FIRST-GO): ASKS the wave206 landing audit of git31's row
  `t_261212143655ccb723` (chain, READY->LANDED, squash, chunk, ranked lesson);
  BEST reuse the seat's two-clock + blob + chunk-replay method, now with the
  19-commit replay, the 0.45x span inversion, the age-structure measurement
  and the ninth-cut censor re-measurement; DATA brief-relayed done 17:14:26Z
  against the git-measured commit 17:10:53Z (213 s), band 184-244 s (n=17),
  READY sha absent so the leg is the bracket [213, 9451] s, `notes_of` still
  drops `at` at this freeze; PLAN checker runs brief CHECK + freshness + full
  pytest.
- First executable builder step (lesson rank 1): keep `at` in `notes_of`
  (`burst/supervisor.py:102-106`), red test first, then carry READY at + sha
  into the LANDED note / fill brief allocation.
- Only file changed: `studies/git31-wave206-landing-1212.md` (new).

## FILES

- `studies/git31-wave206-landing-1212.md` (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted per the landed precedent
  `studies/git31-wave191-landing-1212.md` and
  `studies/git12-wave208-landing-1212.md`.