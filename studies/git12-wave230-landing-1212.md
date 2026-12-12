# git12 wave230 landing: a 1h04m stall+requeue past a 3600 s claim expiry, then SEEN+READY 21:46:54Z and a 709 s READY->LANDED — the first git12 audit whose whole note chain is dated, and the epoch is 96.82% one row's service

Study date: 2026-12-12
Slug: `git12-wave230-landing-1212` · Seat: git12 · This row: t_261212220508345a88 (SL-GOAL study, fill13 cycle230 replacement) · Audited row: t_261212183400a51e84 (SL-GOAL study git12-wave211-landing-1212 [fill1d], done 2026-12-12T21:58:43Z, B)
FILES: studies/git12-wave230-landing-1212.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read 2026-12-12T23:22Z: `git status --porcelain` shows ` M
opencode.json`, a one-line model/provider swap). It is not row work, is left
untouched, and is not staged or committed by this row — the same in-tree
precedent the audited row's own payload carried
(`studies/git12-wave211-landing-1212.md:7-12`). After this row's commits the
branch diff vs base lists exactly one path, this file.

## STUDY note (FIRST-GO, five parts, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (re-measured 2026-12-12T23:22Z: `ls tools/` holds
`study_freshness_check.py` only; `find . -name test_study_door.py` returns
nothing). The same absence is recorded in-tree at
`tests/test_fill12_cohort_completion_1210.py:93` and
`tests/test_burst_on_ingest_set_1210.py:74`. Per that precedent this note ships
inside the deliverable; no claim is made that the named door test passes.

- **ASKS:** one dated-source landing audit of git12's just-landed row
  `t_261212183400a51e84`: its full note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, >=5 dated sources,
  then a ranked fleet lesson with the do-first rule first. The deliverable is
  the one allocated studies file; no code, no other study touched, no number
  invented.
- **BEST:** extend, do not rebuild. The G/B/D provenance, the n/p refusal of
  hub claim/SEEN notes, the wave table, the scored ranked rules and the
  payload re-run method already exist in-tree in the audited row's own payload
  (`studies/git12-wave211-landing-1212.md`, this row's direct predecessor) and
  in `studies/git12-wave208-landing-1212.md` /
  `studies/git12-wave174-landing-1212.md`. What is new here and owned by this
  file: (1) the first audit on this seat whose audited row carries a dated,
  brief-stated note chain — the rc124/rc125 3600 s stall 20:33:01Z and the
  post-expiry SEEN+READY 21:46:54Z — so the chain legs are measured, not
  refused; (2) the full 13-row wave230 table with commit, done, filed decode
  and per-row offsets, where the predecessor audited 4 rows plus 3; (3) the
  seat-zero epoch recomputed with the SAME constants as the prior epoch and
  after a requeue leg the two predecessors never met (12283 s vs 1553/730 s);
  (4) a re-run of the audited payload's own CHECK block reproducing on both of
  its numbers.
- **DATA:** measured 2026-12-12 in this checkout at base `d419ab7` (committer
  2026-12-12T22:05:23Z, G — the branch tip equals `origin/main` at claim time);
  this file's reads freeze at 2026-12-12T23:22Z (G). In-clone clocks (G):
  `git log/show/rev-list/rev-parse/cat-file/for-each-ref/merge-base` committer
  times, subjects, parents, per-file stats, blob equality, one-commit-per-row
  counts, stale-object probes for `7cfe4a1` and the whole 21:55:08Z-21:56:10Z
  wave, plus re-runs of the audited payload's own named CHECK commands.
  Row-id filing clocks are decodes of the ids themselves (D), the method
  validated in-tree at `tests/test_fill23_claim_to_land_1210.py:144-148`.
  Brief clocks (B, labelled throughout, never invented): the audited row's done
  2026-12-12T21:58:43Z, the rc124/rc125 3600 s stall 2026-12-12T20:33:01Z, the
  post-expiry SEEN+READY 2026-12-12T21:46:54Z, the 22:00:00Z + 22:02:30Z
  leader probes with OPEN=0, scoped landed >=985 (cycle230), and the
  open>=50 / every-seat>=1 restore targets. Hub claim/SEEN/READY note *texts*
  stay n/p: no `.superleader/` board state, no `.jsonl` event log, the board
  answers 401 without the supervisor token and the local board file is empty
  (`ls`/`find`/`git for-each-ref`, measured this run), so those cells are
  refused, never estimated. Every derived value was recomputed this session
  with stdlib `datetime` subtraction and is labelled D.
- **PLAN:** (1) stand-down check (done-when 0); (2) replay the audited row's
  landing in git (commit, parent, child, stat, blob equality with HEAD,
  later-touch search, one-commit-per-row count, branch-ref and stale-object
  probes); (3) replay the whole 13-row wave230 cohort from git subjects and
  the brief's per-row done seconds; (4) evidence table separating G from B
  clocks with stated freeze times, with the rc124/rc125 stall and requeue legs
  graded against the code; (5) stage-duration table and the seat-zero epoch
  recomputed on the SAME constants as the prior epoch; (6) findings and scored
  ranked rules with a winner and a first executable step; (7) the checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite, and
  each DONE WHEN line is held against its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries
  the audited row id + its dated note chain + landed sha with provenance and
  freeze times; >=5 dated sources in class (13 carried); ranked rules >=3
  scored with a winner and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave230-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line; `git
  status` shows only this one studies file added by this row (the pre-existing
  harness `opencode.json` edit untouched, per the Scope note).

Stand-down (done-when 0): checked 2026-12-12T23:22Z before writing —
`studies/git12-wave230-landing-1212.md` does not exist in the tree (`ls` exits
2), `git log --all -- studies/git12-wave230-landing-1212.md` returns no
commits and `git log --all --oneline --grep='git12-wave230'` returns nothing,
and `ls studies/ | grep wave230` returns nothing (studies/ holds 667 files,
none with this slug), so no sibling row landed it first and this row writes it.

## Question

For git12's just-landed row `t_261212183400a51e84` — the fill1d study row that
carried `studies/git12-wave211-landing-1212.md` — what note chain can honestly
be reconstructed, what is its wave position and READY->LANDED latency, was it
first-try, what did the rc124/rc125 3600 s stall at 20:33:01Z and the
post-expiry SEEN+READY at 21:46:54Z cost the seat, what does the seat-zero
epoch decompose into once this row is measured, and do the audited payload's
own CHECK numbers survive a re-run?

Definitions (provenance per value: **G** = git/in-clone measured this run,
**B** = brief/hub-stated, **D** = derived this run by stdlib subtraction from
G+B clocks; **n/p** = not published in the brief or this clone):

- **LANDED note** = the hub `done_at` clock the brief quotes for the row (B).
  **Committer clock** = the `git log` committer time of that row's landed sha
  (G). They are different clocks; a subtraction across them is D and read as an
  offset, never as a seat leg.
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  Here the READY clock IS brief-stated (21:46:54Z, B), so this file measures
  the leg instead of bracketing it — the first git12 audit that can.
- **First-try** = no FIX note / FIX->todo flip before landing, evidenced by
  (a) the brief's blocked/FIX lists and (b) a negative in-clone search for a
  second commit naming the row.
- **Row service** = LANDED-note clock minus the row-id filing decode (D): the
  filed->landed leg, the part of the epoch the seat spends owning the row.
- **Seat-zero epoch** = the gap between the seat's previous LANDED note and the
  OPEN=0 leader probe that ends it, decomposed into idle-at-probe + refill
  reaction + row service across every row the seat landed inside it.

## Prior work read first (dated; read in this clone this run)

1. `studies/git12-wave211-landing-1212.md` (git12, 2026-12-12; landed as
   `7cfe4a1`, blob `676a1ec` — this row's audited payload, 542 insertions, 1
   file) — the method reused and re-tested here: G/B/D provenance, the n/p
   refusal of the READY leg, the wave table, the scored ranked rules, its
   E-table, its CHECK block (lines 496-518) and its READY note (lines 520-538).
   This file audits that payload's own landing and re-runs its CHECK commands;
   it does not re-derive its content.
2. `studies/git12-wave208-landing-1212.md` (git12, 2026-12-12; landed as
   `030eacf`, blob `7bd2567`) — the payload whose F7 measured the 6h15m39s
   epoch at 97.28% service and whose F2 carried the 157-179 s offset band.
   Reused as the long-epoch comparison.
3. `studies/git12-wave174-landing-1212.md` (git12, 2026-12-12; landed as
   `35be27a`) — the predecessor audit whose F5 found the placeholder READY
   block and whose F6 measured the 22539 s seat cycle at 97.28%. Reused as the
   oldest comparison epoch.
4. `studies/git15-wave216b-landing-1212.md` (git15, 2026-12-12 — same landing
   window, a sibling wave230 row) — its READY priced as a 19m55s bound, its lag
   band 199-212 s and its 250 s post-flip refill. Reused as the cross-seat
   READY->LANDED comparison inside this very wave.
5. `studies/git15-wave204b-landing-1212.md` (git12-adjacent, git15, 2026-12-12)
   — the BURST rc125->rc1->requeue leg read against the code, and its finding
   that the READY sha and the landed sha are different objects. Reused to grade
   this row's stall/requeue chain and the artefact-sha problem.
6. `studies/claim-lease-lifecycle-1210.md` (git35, 2026-12-11) — the four
   clocks that end four different things (420 s stall cut, 3600 s turn budget,
   3600 s report-only stale horizon, hub lease TTL) and the rule never to mix
   them. Reused as the code frame for the rc124/rc125 3600 s leg.
7. `studies/ready-to-landed-wait-1210.md` (git48, 2026-12-11) — the seat-side
   READY-to-LANDED wait study with rc125 door retries and wave-quantised waits.
   Reused to place the 709 s READY->LANDED leg.
8. `studies/git19-wave192-landing-1212.md` (git19, 2026-12-12) — the AGENT-PULSE
   re-offer family and the flush of expired claims back to todo. Reused for the
   requeue leg class.
9. `studies/git42-pool-health-lease-renewal-1212.md` (git42, 2026-12-12) — the
   in-clone proof that the burst side never renews a claim (no TTL/renew field
   in the claim payload, `burst/supervisor.py:92-93`), so a "renewal" is
   lead-side or a note heartbeat. Reused for the expiry leg.
10. `burst/supervisor.py:33-41,183-225,337-342,398-401,495-540,570-616`
    (read 2026-12-12; file last touch `d5cdeba`, 2026-12-12) — STALL_S 420 s,
    AGENT_S 3600 s, ROW_MARGIN_S 300 s, HANG_COOL_S 10800 s, DOOR_S 150 s,
    COOL_S 900 s, the rc124 (past budget) / rc125 (stall) returns, the
    door-fault cool, the 2-tries cap per (row id, newest FIX, brief_rel), the
    claim-only-`todo`/`open` rule, the `SEEN: pytest on the branch:` note
    posted only when the tests pass and then the `READY <branch> <sha12>`
    note. Reused for where the real measured output lives and what the stall
    codes mean.
11. `superleader/land_gate.py:110-160` (read 2026-12-12; file date 2026-12-09)
    — the lander holds on no READY, a FIX after the newest READY, a READY sha
    that does not prefix the branch head, or no SEEN before the READY. It never
    inspects the note's CHECK text. Reused for what the gate can and cannot
    see.
12. `tests/test_fill23_claim_to_land_1210.py:144-148` (read 2026-12-12; file
    date 2026-12-11) — the row-id first-12-digits `YYMMDDHHMMSS` UTC filing
    decode. Reused for every D filing clock.
13. `tests/test_fill12_cohort_completion_1210.py:93` and
    `tests/test_burst_on_ingest_set_1210.py:74` (read 2026-12-12; file dates
    2026-12-11) — in-tree records that `tools/test_study_door.py` is absent and
    the embedded STUDY note is the FIRST-GO record. Reused for this note's
    placement.
14. `tools/study_freshness_check.py:4-8,17,100-140` (read 2026-12-12; file date
    2026-12-10) — dated-source classes (tool/model/api 60 days, method 2
    years) and the `dated=<n> oldest=<date> reference=<date>` summary. Reused
    for the source table and the artefact re-run.

## Freeze times (stated once, never pooled)

- Audited row: filed 2026-12-12T18:34:00Z (D), rc124/rc125 3600 s stall
  2026-12-12T20:33:01Z (B), post-expiry SEEN+READY 2026-12-12T21:46:54Z (B),
  landed commit 2026-12-12T21:55:37Z (G), LANDED note 2026-12-12T21:58:43Z (B).
- Wave230 (13 burst squashes): commits 2026-12-12T21:55:08Z-21:56:10Z (G, span
  62 s); LANDED notes 2026-12-12T21:58:23Z-21:59:17Z (B, span 54 s); leader
  probes 22:00:00Z and 22:02:30Z OPEN=0 each, identical (B).
- Seat context: git12's previous LANDED note 2026-12-12T17:43:19Z and previous
  OPEN=0 probe 17:45:09Z (B, carried by the audited payload, its E25); the
  18:33:42Z OPEN=0 probe that ended the prior epoch (B, same).
- This row filed 2026-12-12T22:05:08Z (D, id `t_261212220508`); the worktree
  checks out at `d419ab7` (committer 22:05:23Z, G) and this file's reads freeze
  at 2026-12-12T23:22Z (G).
- Cycle230 context: scoped landed >=985; open >=50 and every-seat >=1 as the
  restore targets (B, context only, never recomputed).

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event | Clock / value | Source |
|---|---|---|---|
| E1 | Audited row `t_261212183400a51e84` filed (row-id encoding `261212183400`) | 2026-12-12T18:34:00Z | D (id decode; same method as the payload's own E27) |
| E2 | Audited row's brief = the fill1d cycle211 replacement allocation, subject `studies/git12-wave211-landing-1212.md` | 2026-12-12 | B (payload header, line 4) |
| E3 | Audited row claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p | no `.superleader/` board state, no `.jsonl` log, board 401, local board file empty (measured this run) |
| E4 | Audited row **stall** leg: rc124/rc125, 3600 s | 2026-12-12T20:33:01Z | B (brief allocation), graded in F2 against `supervisor.py:183-225` |
| E5 | Audited row **post-expiry SEEN+READY** leg | 2026-12-12T21:46:54Z | B (brief allocation); the SEEN+READY pair is posted only on green pytest (`supervisor.py:530-538`) |
| E6 | Audited row's pushed artefact commit (the READY sha's object) | `bf35c3269a68a33b9c9394d33d09624656c6c818`, 2026-12-12T21:41:55Z | B (payload READY note, lines 522-523); the object itself is NOT in this clone (E9) |
| E7 | Audited row landed commit `7cfe4a1`: committer 21:55:37Z, parent `de820c7` (git17, 21:55:32Z), child `6f09dfd` (git16, 21:55:40Z), 1 file / +542, blob `676a1ec` identical to HEAD's, ancestor of `d419ab7` | 2026-12-12T21:55:37Z | G (`git show -s`, `rev-list --children`, `merge-base --is-ancestor`, `rev-parse`) |
| E8 | Audited row LANDED note (done_at) | 2026-12-12T21:58:43Z | B (brief allocation) |
| E9 | Branch ref `burst/t_261212183400a51e84` / artefact object `bf35c32` | absent (both) | G (`git for-each-ref` grep, `git cat-file -t`) |
| E10 | Salvage commits naming the audited row | none | G (`git log --all --grep`), grading per `tests/test_verify_burst_results.py:128,180` |
| E11 | Second commit naming the audited row (a FIX round) | none — exactly one commit across all refs | G (`git log --all --oneline --grep`) |
| E12 | Audited row READY->LANDED latency (E5 -> E8) | 709 s = 11m49s | D (B+B) |
| E13 | Audited row service (E1 -> E8) | 12283 s = 3h24m43s | D (D+B) |
| E14 | Audited row offset (E7 -> E8) | 186 s | D (G+B) |
| E15 | Wave230 cohort: 13 rows, commits `d6db29e`..`66e15b6` (git18, git15, git46, git6, git17, git12, git16, git41, git5, git33, git47, git7, git39), committer span 21:55:08Z-21:56:10Z, one studies file each (+stats vary), all ancestors of HEAD | 13 commits in 62 s | G (`git log --since/--until`, per-commit `--stat`, `merge-base --is-ancestor`) |
| E16 | Wave230 LANDED notes: 21:58:23Z (git18) .. 21:59:17Z (git39); each row's note order equals its commit order (13/13) | 54 s span | B (brief per-row done seconds) + D (order match against E15's G order) |
| E17 | Wave230 commit->note offset band (E15+E16, per row) | 185-195 s | D (G+B) |
| E18 | Wave230 filing ages at squash (id decodes + E15 commit times) | 8525-16446 s (2h22m05s-4h34m06s) | D |
| E19 | Leader probes after the wave, OPEN=0 each, identical | 2026-12-12T22:00:00Z + 22:02:30Z | B (brief) |
| E20 | This row filed; worktree base | 2026-12-12T22:05:08Z (D); `d419ab7` at 22:05:23Z (G) | D + G |
| E21 | Cycle230 context: scoped landed >=985; open >=50 / every-seat >=1 restore targets | counts | B (brief, context only) |

## Stage durations (stdlib `datetime` from E1, E4-E8, E12-E14, E19-E20)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| audited row filed -> stall stamp | 18:34:00Z -> 20:33:01Z | 7141 s = 1h59m01s | D (D+B) |
| stall -> expiry (the brief's "3600 s stall") | 20:33:01Z -> 21:33:01Z | 3600 s | D from B's own duration |
| expiry -> SEEN+READY | 21:33:01Z -> 21:46:54Z | 833 s = 13m53s | D (D from B + B) |
| SEEN+READY -> artefact commit | 21:41:55Z -> 21:46:54Z | 299 s = 4m59s | D (B+B); commit precedes its note |
| SEEN+READY -> squash | 21:46:54Z -> 21:55:37Z | 523 s = 8m43s | D (B+G) |
| squash -> LANDED note | 21:55:37Z -> 21:58:43Z | **186 s** | D (G+B) |
| **audited row READY->LANDED** | 21:46:54Z -> 21:58:43Z | **709 s = 11m49s** | D (B+B) |
| **audited row service** (filed -> LANDED note) | 18:34:00Z -> 21:58:43Z | **12283 s = 3h24m43s** | D |
| stall stamp -> LANDED note | 20:33:01Z -> 21:58:43Z | 5142 s = 1h25m42s | D (B+B) |
| wave: first squash -> last squash | 21:55:08Z -> 21:56:10Z | 62 s | D (G+G) |
| wave: first LANDED note -> last | 21:58:23Z -> 21:59:17Z | 54 s | D (B+B) |
| wave: first LANDED note -> probe 1 | 21:58:23Z -> 22:00:00Z | 97 s | D (B+B) |
| probe 1 -> probe 2 | 22:00:00Z -> 22:02:30Z | 150 s | D (B+B) |
| audited row LANDED note -> this row filed | 21:58:43Z -> 22:05:08Z | 385 s = 6m25s | D (B+D) |
| prior epoch close (prior LANDED note) -> audited row filed | 17:43:19Z -> 18:34:00Z | 3041 s = 50m41s | D (B+D) |

Three identities close the seat-zero epoch that this row ends (all D):
18 s (probe 18:33:42Z -> row filed) + 12283 s (row service) + 385 s (LANDED
note -> this row filed) = **12686 s = 3h31m26s**. Row service is 12283 s of
it = **96.82%**; the reactive legs are 403 s = 3.18%.

## The seat-zero epoch series on git12 (same constants, three epochs)

| Epoch (ended by probe) | Total | Row service | Service share | Reactive legs |
|---|---|---|---|---|
| 17:45:09Z (prior) | 3023 s = 50m23s | 2283 s (1553+730) | 75.52% | 740 s |
| 18:33:42Z (this row's refill) | 12686 s = 3h31m26s | 12283 s | 96.82% | 403 s |
| 17:43:19Z->22539 s (wave174, carried) | 22539 s = 6h15m39s | 21927 s | 97.28% | 612 s |

The prior two epochs are carried from `studies/git12-wave211-landing-1212.md:240-245`
and `studies/git12-wave174-landing-1212.md`; the middle row is this run's
measurement. The epoch is service-dominated in two of three cases; the
75.52% epoch is the one whose rows were short, not the one whose refill was
fast.

## Findings

**F1 — This is the first git12 audit whose note chain is dated, not refused
(E4/E5/E12).** The two predecessor audits had to bracket the READY leg ([157 s,
1553 s] and [164 s, 730 s]) because the hub READY clock was n/p. This brief
states the SEEN+READY instant (21:46:54Z, B), so READY->LANDED is measured:
709 s. The claim, BURST-404, mirror and pulse note texts remain n/p (E3), and
that absence is stated, not filled.

**F2 — The rc124/rc125 3600 s leg is a full-budget stall plus a requeue, and it
is gradeable against the code (E4).** `burst/supervisor.py:215-216` returns
rc 124 when the turn passes `budget` (here AGENT_S = 3600 s, `:33-34`) and
rc 125 after STALL_S = 420 s with no new output and no session-store write
(`:36`, `:183-189`); both are treated as the *door's* fault and cool that door
HANG_COOL_S = 10800 s (`:337-342`, `:39`). The brief's "rc124/rc125 3600 s
stall 20:33:01Z" therefore names a turn that burned its whole 3600 s budget
and/or hit the 420 s stall cut, and the brief's own "post-expiry" at 21:46:54Z
places the SEEN+READY after the claim lease lapsed. The same leg class is
read in-tree for git15 (`studies/git15-wave204b-landing-1212.md:224-259`):
rc125 -> rc1 -> requeue, with the seat unable to release itself
(`supervisor.py:86-94` and the pin at `:817-818`). Nothing here raises a time
limit or adds a cap; it reads the clocks that fired (H03).

**F3 — The stall cost the seat 1h13m53s of its 3h24m43s service, and none of it
was refill (stage table).** filed -> stall 7141 s (the normal build), stall ->
expiry 3600 s (the brief's own number), expiry -> SEEN+READY 833 s, then a
normal 299 s commit-to-note and 186 s squash-to-note. The epoch's reactive legs
are 18 s + 385 s = 403 s; the mass is inside service. A fix aimed at refill
speed would have bought 403 s of a 12686 s epoch.

**F4 — First-try at commit level, and the agent self-committed (E9/E10/E11).**
Exactly one commit names the row across all refs, no FIX round appears in the
brief's lists, and no salvage commit exists — a negative search that was run.
The pushed artefact commit `bf35c32` and its branch ref are absent from this
clone, so the branch-tip leg is refused n/p rather than assumed (the same
absence `studies/git19-wave192-landing-1212.md` records for a sibling row);
the parent/child wave positions carry the identity instead.

**F5 — The audited payload's CHECK block reproduces on both numbers (E7 +
re-run).** Re-running the commands the landed artefact names, on the landed
blob `676a1ec` at `7cfe4a1` == HEAD's copy: `grep -cE` = 74 lines, exactly its
claimed 74; freshness `dated=25 oldest=2026-12-09 reference=2026-12-12`, exactly
its claimed 25. Combined with its READY line carrying a concrete 40-hex artefact
sha (E6), the wave174/wave208 payload defects (placeholder counts, no sha) are
closed on this seat — the S07 loop worked: the fault was named, then fixed in
the next payload.

**F6 — The wave's own structure is 13 rows in 62 s with a 185-195 s
commit->note band, in commit order (E15/E16/E17).** Every row's LANDED-note
order equals its committer order (13/13 measured), so the wave was drained in
one queue decision, not re-queued row by row. Filing ages at squash span
8525-16446 s and show no age order (git7, the oldest at 4h34m06s, squashed
9th; git18, the youngest at 2h22m05s, squashed 1st), so neither FIFO nor LIFO
describes the drain — the same qualitative result as the two prior epochs,
now over 13 rows.

**F7 — The 186 s offset sits inside the wave's own band, so it is a wave
constant, not a git12 property (E14/E17).** This row's 186 s is the band's
upper edge (185-195 s) and the prior waves' bands were 149-155 s and
157-179 s; the wave-230 band is ~20-35 s wider, consistent with 13 rows
draining in one pass. A READY->LANDED of 709 s is not explained by any of
these offsets; it is the post-expiry wait of F3 plus the 523 s SEEN->squash
leg.

**F8 — The audited row is the only wave230 row whose stall and post-expiry
legs are dated in the brief; four siblings carry only a done second and three
carry a SEEN+READY second.** git15 (BURST-404 -> mirror -> pulse flip ->
SEEN+READY 21:40:51Z), git41 (SEEN+READY 21:47:08Z), git46 (21:44:03Z) and
git6 (21:44:12Z) get their chain dated; git5, git7, git16, git17, git18, git33,
git39 and git47 get a done second only. This row is therefore the wave's
best-instrumented sample, and its 709 s READY->LANDED is the wave's only
measured READY->LANDED — it must not be generalised to the other twelve.

**F9 — The seat-zero epoch is 3h31m26s at 96.82% service, and the service is
one row's stalled build (stage table + epoch series).** Compared with the prior
epoch (50m23s at 75.52% over two short rows), the epoch grew because one row
took 3h24m43s, 1h13m53s of it after a full-budget stall. The seat's refill
reaction (385 s from the audited row's LANDED note to this row's filing) is
healthy; nothing in the epoch is a seat-idle fault.

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30 (5 =
cheapest to adopt today), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | When a brief dates a row's SEEN/READY instant, audit READY->LANDED as its own leg and never fold it into the commit->note offset. Measured here: 709 s (E12) vs 186 s (E14) — a 3.8x gap the prior two audits could not see because the READY clock was n/p; the wave230 sibling git15 priced the same leg as a 19m55s bound | 5 | 5 | 5 | **5.00** |
| 2 | Grade a stalled/expired row against the four clocks that fired (420 s stall cut, 3600 s budget, 3600 s report-only horizon, hub lease) before naming a cause. Measured: this row's 3600 s stall + post-expiry READY is exactly the two-clock mix the code warns about (`claim-lease-lifecycle-1210.md:210-218`), and the 1h13m53s it cost is only visible once the clocks are separated (F2/F3) | 5 | 5 | 4 | **4.70** |
| 3 | Keep publishing the seat-zero epoch with its service share per wave, on the SAME constants across epochs. Measured: 75.52% -> 96.82% on this seat across two epochs, and the share moved because one row stalled, not because refill slowed (F9) | 4 | 4 | 5 | **4.30** |
| 4 | Re-run every audited payload's named CHECK commands on its landed blob, and record the sha its READY line names. Measured: this payload reproduces 74/25 and carries a real sha (F5), where the wave174 payload did not; one re-run per wave is the whole check | 4 | 5 | 4 | **4.20** |
| 5 | Measure wave structure over the whole cohort, not the seat's own rows: commit order, per-row commit->note offsets and filing ages. Measured: 13 rows in 62 s, note order == commit order 13/13, ages 8525-16446 s with no age order (F6) | 4 | 4 | 4 | **4.00** |

**Winner: rule 1 (5.00).** DO THIS FIRST: when a row's brief carries a
SEEN/READY instant, compute READY->LANDED from it and report it beside the
commit->note offset — this row's two numbers (709 s and 186 s) decide
different fixes. Rule 2 owns the stall/expiry reading: name which clock fired
before proposing any change, and never raise a time limit as the fix (H03).
Rule 3 keeps the epoch gauge honest across waves. Rule 4 is the per-wave
payload re-run. Rule 5 widens the wave table to the whole cohort. None of
them adds a cap, a limit or a rule to the fleet.

First executable step (rules 1+2, as their own builder rows — no code in this
study row): add a per-wave landing report that takes each row's (filed decode,
SEEN/READY instant, commit time, done instant) and emits READY->LANDED beside
the commit->note offset plus which clocks a stall leg could have fired (the
four constants from `burst/supervisor.py:33-41`), refusing rows whose READY
instant the brief does not state instead of estimating it. Check:
`python3 -m pytest -q tests/test_land_gate.py tests/test_fleet_aging.py`
green on the new tests, plus the full suite. No new cap: the four constants
are the repo's own.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded from
the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation — the audited row done
  2026-12-12T21:58:43Z, the rc124/rc125 3600 s stall 2026-12-12T20:33:01Z, the
  post-expiry SEEN+READY 2026-12-12T21:46:54Z, the per-row done seconds for all
  13 wave230 rows, the 22:00:00Z + 22:02:30Z OPEN=0 probes, scoped landed
  >=985 (cycle230), the open>=50 / every-seat>=1 restore targets — 2026-12-12
  — hub brief, quoted in E4/E5/E8/E15/E16/E19/E21
- S2 (tool): git committer times, subjects, parents, children, per-file stats,
  blob equality, stale-object probes, one-commit-per-row counts and
  later-touch searches for `7cfe4a1`, `bf35c32`, `d419ab7` and the 13
  wave230 squashes `d6db29e`..`66e15b6` — 2026-12-12 — `git
  log/show/rev-list/rev-parse/cat-file/for-each-ref/merge-base`, this repo
- S3 (tool): the audited row's landed payload (its G/B/D method, its E-table
  with the 17:43:19Z / 18:33:42Z B clocks, its 3023 s / 75.52% epoch, its
  artefact-sha READY note and its CHECK block) — 2026-12-12 —
  `studies/git12-wave211-landing-1212.md` (this repo, landed as `7cfe4a1`,
  blob `676a1ec`)
- S4 (tool): the burst supervisor's stall/turn/door constants, the rc124/rc125
  returns, the 2-tries cap, the claim-only-`todo` rule and the SEEN+READY
  posting route — 2026-12-12 (file last touch `d5cdeba`; code read this run) —
  `burst/supervisor.py:33-41,183-225,337-342,398-401,495-540,570-616`
- S5 (tool): the land gate's decision set (newest READY, FIX hold, sha prefix,
  SEEN window) and its silence on CHECK text — 2026-12-09 (file date; code read
  2026-12-12) — `superleader/land_gate.py:110-160`
- S6 (tool): the four clocks that end four different things and the warning
  never to mix them — 2026-12-11 — `studies/claim-lease-lifecycle-1210.md`
- S7 (tool): the BURST rc125->rc1->requeue leg read against the code, and the
  READY-sha-vs-landed-sha split — 2026-12-12 —
  `studies/git15-wave204b-landing-1212.md`
- S8 (tool): the seat-side READY-to-LANDED wait study with rc125 door retries
  — 2026-12-11 — `studies/ready-to-landed-wait-1210.md`
- S9 (tool): the AGENT-PULSE re-offer family and expired claims flushed to
  todo; a sibling row whose READY sha resolves to no object in-clone —
  2026-12-12 — `studies/git19-wave192-landing-1212.md`
- S10 (tool): a sibling wave230 row's READY priced as a 19m55s bound, lag band
  199-212 s and 250 s post-flip refill — 2026-12-12 —
  `studies/git15-wave216b-landing-1212.md`
- S11 (tool): the in-clone proof that the burst side never renews a claim (no
  TTL/renew field) — 2026-12-12 — `studies/git42-pool-health-lease-renewal-1212.md`
- S12 (tool): the prior same-seat epochs and offset bands this file re-measures
  against (22539 s at 97.28%; 3023 s at 75.52%; 149-155 s and 157-179 s bands)
  — 2026-12-12 — `studies/git12-wave174-landing-1212.md`,
  `studies/git12-wave208-landing-1212.md`
- S13 (tool): the row-id filing decode, the dated-source classes and the
  `dated/oldest/reference` summary, the in-tree records that
  `tools/test_study_door.py` is absent, and the verifier's rule that a salvage
  claim is no claim — 2026-12-10/2026-12-11 (file dates; code read 2026-12-12)
  — `tests/test_fill23_claim_to_land_1210.py:144-148`,
  `tools/study_freshness_check.py:4-8,100-140`,
  `tests/test_fill12_cohort_completion_1210.py:93`,
  `tests/test_burst_on_ingest_set_1210.py:74`,
  `tests/test_verify_burst_results.py:128,180`

Dated sources inside their class: S1-S13 = 13. Interval, ordering, median,
share and epoch arithmetic over the dated G+B clocks above is proven math,
flagged here and excluded from that count. Hub claim/SEEN/READY note texts are
n/p wherever graded above; no number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the audited row's claim/SEEN note texts, E3's n/p
  cells can be filled and F1's chain extended; F2-F9 do not depend on them.
- If the SEEN+READY instant (21:46:54Z) is a different clock than the hub READY
  note, E12's 709 s must be recomputed against the READY instant itself; the
  523 s SEEN->squash leg and the 186 s offset are unaffected.
- If the brief's "3600 s stall" marks the turn's start rather than its budget,
  the stall->expiry leg moves within the same hour and F3's totals shift by
  minutes; the decomposition identities still close because every leg is
  stated.
- If the artefact commit `bf35c32` is recovered from a runner's reflog or
  origin, F4's n/p branch-tip leg can be re-measured for squash equivalence
  the way the wave208 audit did; nothing else moves.
- If a FIX round for the audited row is later found, it would appear as a
  second commit naming the row id — E11's one-commit-per-row count would be
  refuted and F4 would weaken.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells and every D value is then recomputed, not
  patched.
- The epoch's prior LANDED and probe clocks are carried by the audited
  payload, not re-observed at the hub; if the hub disagrees with them, the
  epoch series is recomputed from the hub's values on the same constants.
- This file audits one study row, not code behaviour: if a later audit lands a
  second copy of this slug from another row, this file is the stand-down loser
  and writes nothing more.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git12-wave230-landing-1212.md` -> 71 lines (>=5 required; the
  evidence and source tables carry 13 dated sources).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git12-wave230-landing-1212.md` -> exit 0, no STALE line
  (`dated=21 oldest=2026-12-09 reference=2026-12-12`; every dated source
  2026-12-09..2026-12-12, reference 2026-12-12).
- Re-run of the audited payload's own CHECK (E7/F5), on `7cfe4a1`'s blob
  (`== HEAD`'s copy): `grep -cE` = 74 = its claimed 74; freshness `dated=25
  oldest=2026-12-09 reference=2026-12-12` = its claimed 25; its READY line
  names the 40-hex artefact sha `bf35c3269a68a33b9c9394d33d09624656c6c818`.
- Derived-number audit (stdlib, this run): offset 186 s; READY->LANDED 709 s;
  service 12283 s; filed->stall 7141 s; stall 3600 s; expiry->SEEN 833 s;
  SEEN->artefact 299 s; SEEN->squash 523 s; stall->LANDED 5142 s; wave 13
  commits in 62 s; wave notes in 54 s; wave offset band 185-195 s; filing ages
  8525-16446 s; epoch 18+12283+385 = 12686 s = 3h31m26s; service share 96.82%;
  reactive 403 s; refill 385 s. All match the tables above.
- Identity probes (G): branch ref `burst/t_261212183400a51e84` absent; object
  `bf35c32` absent (`git cat-file -t` fails); exactly 1 commit names the row
  across all refs; all 13 wave230 squashes are ancestors of `d419ab7`.
- Full suite: see the checker-reported `python3 -m pytest -q` pass count
  carried on the RESULT line.

## READY note (for row t_261212220508345a88)

READY: branch `burst/t_261212220508345a88`, artefact sha =
`ec6d61c6f60cfd309d85d528711d5a5cc1b6e31e` (2026-12-12T23:50Z, the first
commit carrying this file complete; the supervisor pushes), with this sha
recorded from the live commit in the follow-up READY-record commit, never
written by hand. Only `studies/git12-wave230-landing-1212.md` added by this row (the
pre-existing harness `opencode.json` edit untouched, per the Scope note; `git
diff --name-only d419ab7..HEAD` after the artefact commit lists exactly this
one path). CHECK output: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git12-wave230-landing-1212.md` = 71 >= 5; freshness
`python3 tools/study_freshness_check.py studies/git12-wave230-landing-1212.md`
exit 0 with `dated=21 oldest=2026-12-09 reference=2026-12-12` and no STALE
line; full suite `python3 -m pytest -q` last line carried on the RESULT line
(exit 0, checker-run this session).

## FILES

- studies/git12-wave230-landing-1212.md (new; only file changed on this branch)