# git36 wave218 landing at 19:43:34Z: the batch squashed 19:40:50Z with a 164 s offset, its own READY block finally names a sha — and that sha names a deleted branch

Study date: 2026-12-12
Slug: `git36-wave218-landing-1212` · Seat: git36 · This row: t_261212195809230e78
(SL-GOAL fill4b, cycle218 replacement)
Audited row: t_261212170054171d9d (SL-GOAL study git36-wave204-landing-1212 [fill10])
LANDED note: 2026-12-12T19:43:34Z (B) — the last flip of the wave218 window
FILES: studies/git36-wave218-landing-1212.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read 2026-12-12T21:01:10Z: `git status --porcelain` shows ` M
opencode.json`). It is not row work, is left untouched, and is not staged or
committed by this row — the same in-tree precedent the audited row's own payload
carried (`studies/git36-wave204-landing-1212.md:443-447`). After this row's
commits, the branch diff vs base lists exactly one path, this file.

## STUDY note (FIRST-GO, five parts, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` holds `study_freshness_check.py` only,
measured 2026-12-12; the same absence is recorded in-tree at
`studies/git36-wave204-landing-1212.md:86-90` and at
`tests/test_fill12_cohort_completion_1210.py:93`). Per that precedent this note
ships inside the deliverable; no claim is made that the named door test passes.

- **ASKS:** one dated-source landing audit of git36's row t_261212170054171d9d
  (LANDED note 2026-12-12T19:43:34Z, B — one of four landings the 19:43Z wave218
  drew): its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency where evidence bounds it, first-try or FIX-rounds, >=5
  dated sources, then a ranked fleet lesson with the do-first rule first. The
  deliverable is the one allocated studies file; no code, no other study
  touched, no number invented.
- **BEST:** extend, do not rebuild. The G/B/D provenance, the tier grading, the
  wave table, the identity recipe, the scored ranked rules, the opencode.json
  scope note and the n/p refusal of unpublished hub legs already exist in-tree
  (`studies/git36-wave204-landing-1212.md` — the audited payload; its own
  wave191/wave175/wave39 lineage, 2026-12-12). What is new here and owned by
  this file: (1) the audited payload's READY block carries a **concrete sha**
  `883b45e58a432012c882ea69efd15c2593a21edb` — the first in this seat's lineage
  to break the "a commit cannot name its own sha" refusal — and this audit
  re-runs `git cat-file` on it to grade it instead of accepting it; (2) the
  branch ref landscape of wave218 is replayed live (139 surviving
  `refs/remotes/origin/burst/*`, newest 2026-12-12T11:31:42Z), so the claim that
  the READY sha's object is gone is measured, not asserted; (3) the wave's
  landing order is tested against filing age and against the prior wave's band,
  giving an exact monotone reverse-age ordering for the first time in this
  lineage; (4) the audited row's own seat-zero cycle is decomposed end to end and
  the artifact self-reported wall clock is held against it.
- **DATA:** measured 2026-12-12 in this checkout at HEAD `6f0e39b` (committer
  2026-12-12T15:40:25-05:00 = 20:40:25Z, the feed after the wave); this file's
  own reads freeze at 2026-12-12T21:22:55Z. In-clone clocks (G):
  `git log/show/diff/rev-list/rev-parse/for-each-ref/cat-file` committer times,
  subjects, parents, children, per-file stats and tree/blob equality for the
  four wave commits (`5ac3093..d1f2902`), the boundary feeds `3a45066` and
  `132342f`, the 139 surviving burst branch refs, and HEAD; plus a re-run of
  the audited payload's own named CHECK commands and of `git cat-file` on its
  READY sha. Row-id filing clocks are decodes of the ids themselves (D), the
  method validated in-tree at `tests/test_fill23_claim_to_land_1210.py:148-152`.
  Brief clocks (B, labelled throughout, never invented): the four-row LANDED
  window 19:43:24Z-19:43:34Z, the four allocated LANDED seconds, the 19:55:41Z
  probe with OPEN=0 for each of git36/git37/git40/git42, scoped landed >=954,
  open restored >=50 and every-seat >=1. Hub claim/SEEN/READY notes are published
  nowhere in this clone: there is no `.superleader/` board state and no `.jsonl`
  event log (`ls`/`find`, measured this run), refused as n/p, never estimated.
  Every derived value was recomputed this session with stdlib `datetime`
  subtraction and is labelled D.
- **PLAN:** (1) stand-down check (done-when 0); (2) run the identity recipe on
  the four wave commits — one `--all --grep` hit on the row id, ancestor of HEAD,
  one file, blob equality at commit and at HEAD — and record PASS-ID per row;
  (3) grade the audited payload's READY sha with `git cat-file` and map the
  surviving burst branch refs to decide whether the objects are gone by design;
  (4) evidence table separating G from B clocks with stated freeze times;
  (5) stage table on both clocks with D offsets and the identity decomposition of
  the seat cycle; (6) re-run the landed artefact's named CHECK commands and
  record the measured values next to its claims; (7) findings — identity, the
  READY-sha verdict, wave order and band, first-try, the artefact's own numbers,
  the seat-zero cycle; (8) ranked rules scored with a named winner and a first
  executable step; (9) the checker sub-agent runs the brief CHECK, the freshness
  tool and the full suite, and each DONE-10/10 line is held against its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries the
  audited row id + timestamps + landed sha with provenance and freeze times;
  >=5 dated sources in class (13 carried); ranked rules >=3 scored with a winner
  and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave218-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note).

Stand-down (done-when 0): checked 2026-12-12T21:22:55Z before writing —
`studies/git36-wave218-landing-1212.md` does not exist in the tree (`ls` exits
2), `git log --all -- studies/git36-wave218-landing-1212.md` returns 0 commits,
`ls studies/ | grep wave218` returns nothing, and no ref names it, so no
sibling row landed it first and this row writes it.

## Question

For git36's row t_261212170054171d9d — LANDED note 2026-12-12T19:43:34Z (B), the
last of four flips in the 19:43Z wave218 — what note chain can honestly be
reconstructed, is the landed sha the identity-recipe commit in this clone, what
is its wave position and READY->LANDED bound, was it first-try, what does the
seat-zero cycle decompose into once the row's own service leg is measured, and
does the audited artefact's own READY block — the first in this lineage to name a
sha — survive being read back in git?

Definitions (provenance per value: **G** = git/in-clone measured this run,
**B** = brief/hub-stated, **A** = artifact-stated inside the audited payload,
**D** = derived this run by stdlib subtraction from G+B clocks; **n/p** = not
published in the brief or this clone):

- **LANDED note** = the hub `done_at` clock the brief quotes for the row (B).
  **Committer clock** = the `git log` committer time of that sha (G). They are
  different clocks; a subtraction across them is D and read as an offset, never
  as a seat leg.
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  The READY clock is n/p for this row, so this file reports a bound, not a point.
- **First-try** = no FIX note / FIX->todo flip before landing, evidenced by
  (a) the brief's blocked/FIX lists and (b) a negative in-clone search for a
  second commit naming the row.
- **Row service** = LANDED-note clock minus the row-id filing decode (D): the
  filed->landed leg, the part of the seat cycle the seat spends owning the row.
- **Seat-zero cycle** = the gap between a seat's consecutive LANDED notes,
  decomposed into idle-at-probe + refill reaction + row service.
- **Salvage commit** = the supervisor's commit of whatever the agent left
  dirty (`burst/supervisor.py:504-506`), distinct from an agent-authored
  commit.
- **Wave** = the maximal parent-contiguous run of row commits whose LANDED
  notes the brief places inside one window, closed by Feed commits on both
  sides.

## Prior work read first (dated; read in this clone this run)

1. `studies/git36-wave204-landing-1212.md` (git36, 2026-12-12; landed as
   `d1f2902` — this audited row's own payload, 473 insertions, 1 file) — the
   method reused and re-tested here: G/B/D/NIC tiers, the single-`--grep`
   identity recipe, blob-level squash-equivalence, the wave table, the scored
   ranked rules, its E-table, its CHECK block (lines 449-461) and its READY
   block (lines 463-473). This file audits that payload's landing and re-runs
   its CHECK commands; it does not re-derive its content.
2. `studies/git36-wave191-landing-1212.md` (git36, 2026-12-12) — the prior
   generation of the same "seat audits its own wave" pattern, whose rank 1 first
   asked for a `READY <UTC> | by <seat> | sha <branch head>` stamp and whose own
   READY section (lines 396-401) refused the sha. Reused as the lineage's
   baseline for what a READY block looked like two generations ago.
3. `superleader/land_gate.py:110-160` (read 2026-12-12) — the lander holds on
   no READY, a FIX after the newest READY, a READY sha that does not prefix the
   branch head, or no SEEN before the READY. It never inspects the note's CHECK
   text. Reused for what the gate can and cannot see.
4. `burst/supervisor.py:167-178, 504-527` (read 2026-12-12) — `push_branch`
   force-pushes the worktree HEAD to `refs/heads/burst/<row>`; the salvage
   commit, then `pytest -q`, then a `SEEN: pytest on the branch: <tail>` note
   and a `READY <branch> <sha12>` note only when the tests pass. Reused for
   where the real READY sha and the real measured output live.
5. `superleader/branch_prune.py:1-23, 317-361` (read 2026-12-12) — deletes the
   row branches whose commits are already reachable from main, safe `-d` only.
   Reused to explain why the audited READY sha's ref is absent by design.
6. `tests/test_verify_burst_results.py:128,180` (read 2026-12-12) — the verifier
   treats a claim of "the agent left these changes uncommitted" as no claim.
   Reused to grade the salvage commit as a non-agent commit.
7. `tests/test_fill23_claim_to_land_1210.py:148-152` (read 2026-12-12) — the
   row-id first-12-digits `YYMMDDHHMMSS` UTC filing decode and "LANDED note =
   board LANDED timestamp (brief-supplied here)". Reused for every D filing
   clock.
8. `tools/study_freshness_check.py:1-20, 100-140` (read 2026-12-12) — a dated
   source is a valid `YYYY-MM-DD` on a non-heading line; 60-day tool / 2-year
   method thresholds; the `dated=<n> oldest=<date> reference=<date>` summary.
   Reused for the source table and the artefact re-run.
9. `superleader/fleet_aging.py:1-30`, `superleader/fleet_rate.py:1-30` (read
   2026-12-12) — ages every open row and leaves landed rows out unless asked;
   the landed-rows-per-hour reader. Reused as the named extension points for
   the ranked rules' first executable steps.
10. `superleader/landing_events.py:1-20`, `superleader/events.py:70-100` (read
    2026-12-12) — one `row_done` event per landed row, `t` defaulting to
    `time.time()`, "a missing or ``None`` events path writes nothing". Reused
    for the measured absence of an events log.
11. `studies/git12-wave208-landing-1212.md` (git12, 2026-12-12) — the closest
    sibling audit (wave208, six commits, offsets 157-179 s, a 97.28% service
    share), reused as the comparison case for band and cycle shape.
12. `tests/test_fill12_cohort_completion_1210.py:93` (read 2026-12-12) — the
    in-tree record that `tools/test_study_door.py` is absent and the embedded
    STUDY note is the FIRST-GO record. Reused for this note's placement.

## Freeze times (stated once, never pooled)

- Wave window 2026-12-12T19:43:24Z-19:43:34Z; the audited row
  2026-12-12T19:43:34Z; four git rows landed (B, brief).
- Leader probe 2026-12-12T19:55:41Z, OPEN=0 for each of git36/git37/git40/git42
  (B).
- This refill row filed 2026-12-12T19:58:09Z (row-id `261212195809`, D).
- Audited row filed 2026-12-12T17:00:54Z (row-id `261212170054`, D).
- Seat's previous LANDED note (row t_26121214365657b6d9) 2026-12-12T16:43:18Z
  (B, carried by the audited payload at lines 4-7 and 144).
- Audited payload's own wall clock 2026-12-12T18:48Z-18:56Z (A, its line 17) and
  its READY stamp 2026-12-12T18:57:08Z (A, its line 465).
- Cycle218 context: scoped landed >=954, open restored >=50 and every-seat >=1
  (B, context only).
- Git reads at HEAD `6f0e39b` (committer 2026-12-12T20:40:25Z, G), this file's
  own reads frozen at 2026-12-12T21:22:55Z (G).
- Newest surviving `refs/remotes/origin/burst/*` ref is
  `burst/t_26121210371575954c`, committer 2026-12-12T11:31:42Z (G) — 139 such
  refs survive; every wave218 row branch is gone.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row t_261212170054171d9d, seat git36) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding `261212170054`) | 2026-12-12T17:00:54Z | D (id decode; corroborated inside the artefact, line 62) |
| E2 | Claim note | n/p | no `.superleader/` board state, no `.jsonl` event log (measured this run) |
| E3 | SEEN / BURST / mirror notes | n/p | same |
| E4 | STUDY note (FIRST-GO), embedded in the landed artefact | written before its first edit, per its own lines 30-84 | A (`studies/git36-wave204-landing-1212.md:30-84`) |
| E5 | Artefact's READY block: branch `burst/t_261212170054171d9d`; sha `883b45e58a432012c882ea69efd15c2593a21edb`; CHECK lines with `dated=17` and no grep count; suite line named as a checker re-run | 18:57:08Z / full sha / dated=17 | A (artefact lines 451-473) + G re-run (E14) |
| E6 | READY sha's object: `git cat-file -t 883b45e5…` | **does not exist in this clone** | G (`git cat-file -t`, `cat-file --batch-all-objects --batch-check`, this run) |
| E7 | READY sha's refs: local `refs/heads/burst/t_261212170054171d9d` and remote `refs/remotes/origin/burst/t_261212170054171d9d` | **both absent** | G (`git for-each-ref`, this run) |
| E8 | Branch-ref landscape: 139 `refs/remotes/origin/burst/*` survive, newest committer 2026-12-12T11:31:42Z | 11:31:42Z | G (`git for-each-ref`, this run) |
| E9 | Supervisor evidence route: push branch -> `pytest -q` -> `SEEN: pytest on the branch: <tail>` -> `READY <branch> <sha12>` only if tests pass | code order, notes n/p | G code (`burst/supervisor.py:167-178, 504-527`); the note instants are n/p |
| E10 | Landed commit `d1f2902`: committer 19:40:50Z, subject names the row and seat, parent `a55b956`, child `132342f`, ancestor of HEAD `6f0e39b`, 1 file / +473, blob `c2bff8e` identical to HEAD's | 19:40:50Z | G (`git show -s/--stat`, `rev-list --children`, `merge-base --is-ancestor`, `rev-parse`) |
| E11 | Identity recipe on the four wave rows: `--all --grep` on each row id = exactly 1; each sha an ancestor of HEAD; each exactly 1 file; blob at commit = blob at HEAD | PASS-ID 4/4 | G (this run, `git log --all --grep`, `merge-base`, `rev-parse`) |
| E12 | LANDED note (done_at) | 2026-12-12T19:43:34Z | B (brief allocation) |
| E13 | Leader probe OPEN=0 for this seat | 2026-12-12T19:55:41Z, 727 s after E12 | B (brief) |
| E14 | Re-run of E5's named commands on the landed blob: `grep -cE` = 43 lines; `python3 tools/study_freshness_check.py` = `dated=17 oldest=2026-12-09 reference=2026-12-12`, exit 0, no STALE line; the suite line names no number | 43 / dated=17 | G (this run, on blob `c2bff8e` = `d1f2902` = HEAD) |
| E15 | Audited payload's own dated-line claim "…is 37 (measured)" (its line 313) | measured 43, not 37 | G (`grep -cE`, this run) |
| E16 | Re-measure of the audited payload's suite baseline claim "5093 passed, 4 skipped, 312 xfailed" (its lines 389, 458): full `python3 -m pytest -q` this run | **5093 passed, 4 skipped, 312 xfailed** | G (`python3 -m pytest -q`, this run, exit 0) |
| E17 | This refill row filed | 2026-12-12T19:58:09Z, 148 s after E13 | D (id t_261212195809230e78) |
| E18 | Seat's previous LANDED note (row t_26121214365657b6d9) | 2026-12-12T16:43:18Z | B (audited payload, lines 4-7, 144) |

## Stage durations (stdlib `datetime` from E1, E5-E18)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> artifact READY stamp | 17:00:54Z -> 18:57:08Z | 6974 s = 1h56m14s | D (E1 + A) |
| artifact READY stamp -> landed squash | 18:57:08Z -> 19:40:50Z | 2622 s = 43m42s | D (A + G) |
| landed squash -> LANDED note | 19:40:50Z -> 19:43:34Z | **164 s** | D (G+B) |
| artifact READY stamp -> LANDED note | 18:57:08Z -> 19:43:34Z | 2786 s = 46m26s | D (A + B) |
| **READY -> LANDED note** | READY in [18:57:08Z, 19:40:50Z] -> 19:43:34Z | **bound [164, 2786] s** | D (E9 code order) |
| LANDED note -> probe | 19:43:34Z -> 19:55:41Z | 727 s | D (B+B) |
| probe -> this refill row filed | 19:55:41Z -> 19:58:09Z | 148 s | D (B+D) |
| prior LANDED -> this row filed | 16:43:18Z -> 17:00:54Z | 1056 s = 17m36s | D (B+D) |
| **filing -> LANDED (row service)** | 17:00:54Z -> 19:43:34Z | **9760 s = 2h42m40s** | D |
| **seat cycle (prior LANDED -> this LANDED)** | 16:43:18Z -> 19:43:34Z | **10816 s = 3h00m16s** | D |

The service identity: 1056 s (idle-at-probe) + 9760 s (row service) = 10816 s
exactly. Shares: 9.76% / **90.24%**.

## Wave table — four commits (G) joined to the four allocated LANDED notes (B)

Tiers: G committer/subject/parentage measured in this clone this run; B the
brief's per-seat LANDED second; D derived by subtraction, including the row-id
filing decode. The chain is parent-contiguous from `5ac3093` to `d1f2902`
(verified through `git rev-list --children --all`); its boundaries close inside
the clone: the parent of position 1 is `3a45066` (19:25:39Z, a git49 row commit,
14m38s before the window) and the child of position 4 is `132342f` (19:55:03Z, a
git14 row commit, 14m13s after).

| Pos (G) | Seat | Sha (7) | Commit (G) | Filed (D) | Age at commit (D) | LANDED note (B) | Offset (D) |
|---:|---|---|---|---|---|---|---:|
| 1 | git42 | 5ac3093 | 19:40:17Z | 17:22:23Z | 8274 s | 19:43:24Z | 187 s |
| 2 | git37 | 1aba9aa | 19:40:27Z | 17:22:18Z | 8289 s | 19:43:27Z | 180 s |
| 3 | git40 | a55b956 | 19:40:41Z | 17:00:56Z | 9585 s | 19:43:31Z | 170 s |
| **4** | **git36 (audited)** | **d1f2902** | **19:40:50Z** | **17:00:54Z** | **9596 s** | **19:43:34Z** | **164 s** |

Derived wave numbers (D, stdlib): commit span 33 s (19:40:17Z-19:40:50Z);
note span 10 s (19:43:24Z-19:43:34Z) inside the brief's window; commit gaps 10,
14, 9 s (median 10, max 14); offsets 187, 180, 170, 164 s — band 23 s, strictly
decreasing with commit position. Filing ages 8274-9596 s (2h17m54s-2h39m56s), a
filing span of 1322 s (22m02s). The audited row is the oldest of the four by
1311 s over the youngest and landed **last**: the landing order is exactly the
reverse of the filing order (8274-8289-9585-9596 s in landing order
git42<git37<git40<git36). Against `studies/git12-wave208-landing-1212.md`'s
wave208 band 157-179 s (also decreasing), wave218's band sits 3-28 s higher with
a tighter commit cadence — a different wave species, not a slower seat.

## Findings

**F1 — Identity and squash equivalence are measured, not assumed (E10/E11).**
The landed sha `d1f2902` is on the HEAD line: its subject names seat git36 and
row t_261212170054171d9d, its parent is the previous wave commit (`a55b956`,
git40) and its child the next feed (`132342f`, git14), it is an ancestor of HEAD
`6f0e39b`, and it adds exactly one file (+473, the wave204 study). The identity
recipe passes for all four wave rows, not only this one: `--all --grep` on each
row id = 1, each sha an ancestor of HEAD, each exactly 1 file, blob at commit
byte-identical to blob at HEAD (git42 155 insertions, git37 205, git40 524,
git36 473). No branch ref survives for any of the four, so blob equality at HEAD
— not branch comparison — is the only squash-equivalence evidence this wave
offers, and it holds 4/4.

**F2 — The audited payload's READY block finally names a sha, and that sha names
nothing (E5/E6/E7/E8).** Its line 467 carries the full 40-hex
`883b45e58a432012c882ea69efd15c2593a21edb` — the first READY block in this seat's
lineage to break the wave191 refusal ("a commit cannot name its own sha",
`studies/git36-wave191-landing-1212.md:396-401`) and the first to break the
wave208 sibling's placeholder `PASS_LINE_PLACEHOLDER`. Measured back:
`git cat-file -t` on that sha fails ("could not get object info"), it appears in
no object in the clone, neither `refs/heads/burst/t_261212170054171d9d` nor its
remote counterpart exists, and the newest surviving remote burst ref is
2026-12-12T11:31:42Z — 8h29m before this row's branch was pushed. So the sha is
unverifiable in-clone, and unverifiable *by design*: `branch_prune.py:1-23,317-361`
deletes row branches once merged into main (the same prune the audited payload's
own S13 records). The block is a real improvement on its two predecessors and it
still does not close the gap it was written to close, because a sha typed inside
the artefact is a claim about a ref the fleet deletes. What a later auditor can
actually recover is the blob's content (F1), never that sha.

**F3 — READY->LANDED has a defensible bound here, not the wave208 sibling's
tight point (E9).** The supervisor posts the SEEN and READY notes only after
`pytest -q` passes (`burst/supervisor.py:504-527`) and the lander acts on that
READY before the squash. The audited row's own artifact stamp (A, 18:57:08Z) sits
inside that window and its artifact wall clock (A, 18:48Z-18:56Z) corroborates
it, so the READY clock lies in [18:57:08Z, 19:40:50Z] and READY->LANDED lies in
**[164, 2786] s**. The READY instant itself stays n/p: the board note is not in
the clone, and the lower bound rests on code order plus the artifact stamp,
never on a recorded note. The 164 s squash->note leg and the 2622 s
stamp->squash leg are separate quantities and are never summed into a latency.

**F4 — First-try at commit level, and the agent did commit its own work (E6/E9/
E10).** Exactly one commit on the main line names the row (`d1f2902`) and the
artefact carries one STUDY note and no FIX text; the brief names no FIX round.
So: first-try on the evidence available. Unlike the wave208 audited row — where
the only pre-squash commit was a supervisor salvage ("the agent left these
changes uncommitted", `burst/supervisor.py:506`) that the verifier treats as no
claim (`tests/test_verify_burst_results.py:128,180`) — this landing has no
salvage commit on the main line, so `d1f2902`'s +473 is the agent's own commit
and the supervisor's own `pytest -q` is the check that actually gated it. The
gap this leaves is the READY sha's (F2), not the authorship.

**F5 — The audited payload's own numbers mostly survive a re-measure; one does
not (E14/E15/E16).** Re-running the commands its CHECK block names on the same
blob: the freshness tool returns exactly its claimed
`dated=17 oldest=2026-12-09 reference=2026-12-12` with exit 0 and no STALE line;
the full suite returns exactly its claimed baseline `5093 passed, 4 skipped,
312 xfailed` (exit 0). But `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the blob
returns **43** lines, while its line 313 claims "…is 37 (measured)", and its
brief-CHECK line (451-452) names the command and a "floor >= 5" but carries no
measured count at all. So the artefact is honest where it prints a number it
actually ran and opaque where it names a command it does not re-quote — the same
half-measured READY record the wave208 sibling landed, one generation improved.

**F6 — The seat-zero cycle is 90.24% row service, and the service leg is not
evenly split (E1/E12/E17/E18).** The gap between this seat's consecutive LANDED
notes is 10816 s, decomposing exactly into 1056 s idle-at-probe + 9760 s row
service. Inside the service, 6974 s (71.46%) precede the artifact's own READY
stamp, 2622 s sit between the stamp and the squash, and 164 s are the lander's
offset. The wave208 sibling's cycle was 97.28% service over a 21927 s service
leg; this wave's is shorter in absolute terms and slightly more refill-friendly,
but the shape is identical: refill is 1056 s and probe->filing 148 s, neither of
which a refill optimization can shrink by more than a quarter, while the 6974 s
filed->stamp leg is the one with no gauge on it.

**F7 — The wave aged 2h18m-2h40m and landed oldest-last, so it is a drain of
aged rows, not a fresh fill (wave table).** Four rows spanning 1322 s of filing
time, each 8274-9596 s old at its commit, squashed in 33 s, with a strictly
decreasing offset band 187-164 s. Two readings are available and both are
recorded: the landing order is exactly reverse-filing (oldest last), and the
offset falls monotonically with position (187 -> 164 s), so the later a row
landed the fresher its hub note was. Neither reading licenses carrying the
band: wave208's 157-179 s band came off a 8709-21750 s filing spread, and this
wave's 164-187 s band off a 8274-9596 s one.

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30 (5 =
cheapest to adopt today), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Make the READY record verify *after* the prune: the LANDED note the board keeps must carry the branch head sha and tree it squashed, and a READY block that names a sha whose object no longer exists must be graded as a claim, never as evidence. Measured here: the audited payload printed the first full sha in its lineage and the object is gone (`git cat-file -t` fails, no ref, newest surviving burst ref 11:31:42Z), while `land_gate.decide` checks only that the READY sha prefixes the head and never re-reads it later (F2, Prior work 3). The fix is the note, not the artefact | 5 | 5 | 5 | **5.00** |
| 2 | Grade the artefact's own numbers by re-running its named commands on the landed blob before quoting them, and publish the re-measured value beside the claimed one. Measured here: `dated=17` and `5093 passed, 4 skipped, 312 xfailed` reproduce exactly, the payload's "37" does not (43), and its brief-CHECK line prints no count (F5). An auditor who trusts a study's CHECK block without a re-run inherits its misses | 5 | 5 | 5 | **5.00** |
| 3 | Report the READY->LANDED leg as a bound with both ends labelled, and never sum the artifact stamp->squash leg into it. Measured here: bound [164, 2786] s from code order plus the artifact stamp, with the READY instant n/p (F3). A point value would require the hub note, which this clone does not hold | 5 | 4 | 4 | **4.60** |
| 4 | Recompute the wave band from the wave's own filing ages and offsets, never carry the previous wave's band or the seat's history. Measured here: 8274-9596 s ages, offsets 187-164 s strictly decreasing, against wave208's 8709-21750 s ages and 157-179 s band (F7) | 5 | 5 | 3 | **4.20** |
| 5 | Read the seat-zero cycle as service-dominant before touching refill: 90.24% service here (9760 s of 10816 s) with refill at 1056 s and probe->filing 148 s, and the largest ungauged leg is the 6974 s filed->stamp span (F6). Do not optimize the two legs that are already under 18 minutes | 4 | 5 | 4 | **4.10** |

**Winner: rule 1 (5.00).** DO THIS FIRST: make the LANDED note carry the branch
head sha and tree the lander squashed, so the one durable record a later auditor
still holds is self-verifying — and grade any READY block that names a sha the
clone cannot resolve as a claim. The audited row's block is the red fixture: it
carries the lineage's first full sha and that sha resolves to nothing.
Rule 2 (5.00, tied on weight, ranked second only because it needs a live re-run
rather than one extra note field) is the discipline that keeps every other
number in this file honest; it was run here on E14-E16.

First executable step (rules 1+2, as their own builder rows — no code in this
study row): extend the LANDED-note writer (the route that already posts
`READY <branch> <sha12>` at `burst/supervisor.py:538`, and the landing-event
carrier at `superleader/landing_events.py:1-20` which already emits one
`row_done` per landed row) to record the branch head sha and tree of the squash
beside the `row_done` event; its test fails red first on the audited payload's
READY block (expected hold: the sha resolves to no object) and green on a note
that carries head sha + tree recoverable by `git cat-file`. For rule 2, add a
check that re-runs a study's own named CHECK commands on its landed blob and
reports the claimed-versus-measured pair; it fails red on the audited payload's
"37" and on any CHECK line that names a command without printing its count.
Check: `python3 -m pytest -q tests/test_landing_events.py
tests/test_fill23_claim_to_land_1210.py` green on the new tests, plus the full
suite.

## What would refute this study

- If a hub export publishes this row's claim/SEEN/READY instants, F3's
  [164, 2786] s bound should be replaced with the measured leg and F6's 6974 s
  split between queue wait, claim and build; F1, F2, F4, F5 and F7 do not
  depend on it.
- If the branch ref `burst/t_261212170054171d9d` is shown to survive somewhere
  outside this clone with its object, F2 weakens from "the artefact cannot
  verify itself" to "this checkout cannot"; the claim as written is scoped to
  this clone's measured ref landscape (E6-E8).
- If the squash is shown to be a re-commit of the READY sha's tree (rather than a
  tree-equivalent commit of the blob), F1's blob-equality evidence stands either
  way, since `c2bff8e` is byte-identical at commit and at HEAD.
- If a FIX round for this row is later found, it would appear as a second commit
  naming t_261212170054171d9d — E10/E11's count of one landed commit would be
  refuted and F4 would weaken.
- If the wave had a row outside `5ac3093..d1f2902` (e.g. a fifth landing with no
  commit in this segment), the four-commit chain reading would be refuted; the
  chain is parent-contiguous and boundary-closed in the clone, so only a
  non-commit landing event could do it, and none is recorded.
- If the audited payload's "37" is shown to count a different pattern than
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` (its line 313 does not name one), F5's
  miss narrows to a wording defect; the measured value 43 is reproduced either
  way and the brief-CHECK line's missing count is unaffected.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells and every D value is then recomputed, not
  patched.
- The audited row's payload is a study row, not a code change; if a later audit
  lands a second copy of this slug from another row, this file is the
  stand-down loser and writes nothing more.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded from the
count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation — the four-row LANDED window
  2026-12-12T19:43:24Z-19:43:34Z, the four allocated LANDED seconds, the
  2026-12-12T19:55:41Z probe with OPEN=0 per seat, the >=954 scoped-landed count
  and the open/seat restore targets — 2026-12-12 — row t_261212195809230e78
  brief (hub), quoted in E12-E13 and the wave table
- S2 (tool): git committer times, subjects, parents, children, per-file stats,
  tree and blob equality for the four wave shas `5ac3093..d1f2902`, the boundary
  row commits `3a45066`/`132342f`, and HEAD `6f0e39b`; plus `git cat-file` on the
  READY sha and the 139 surviving burst refs — 2026-12-12 —
  `git log/show/diff/rev-list/rev-parse/for-each-ref/cat-file`, this repo at HEAD
  `6f0e39b`
- S3 (tool): the audited row's landed payload (its STUDY note, its wave204
  cohort table with the 16:43:18Z B clock, its CHECK block and its READY block) —
  2026-12-12 — `studies/git36-wave204-landing-1212.md` (this repo, landed as
  `d1f2902`, blob `c2bff8e`)
- S4 (tool): the supervisor's push + salvage + pytest + SEEN/READY route (`READY
  <branch> <sha12>`) — 2026-12-12 (code read) —
  `burst/supervisor.py:167-178, 504-527`
- S5 (tool): the branch-prune rule that deletes row branches already reachable
  from main with the safe `-d` only — 2026-12-12 (code read) —
  `superleader/branch_prune.py:1-23, 317-361`
- S6 (tool): the land gate's decision set (newest READY, FIX hold, sha prefix,
  SEEN window) and its silence on CHECK text and on later sha resolution —
  2026-12-09 (file date; code read 2026-12-12) — `superleader/land_gate.py:110-160`
- S7 (tool): the verifier's rule that a salvage claim is no claim — 2026-12-12
  (code read) — `tests/test_verify_burst_results.py:128,180`
- S8 (tool): the row-id filing decode and "LANDED note = board LANDED timestamp
  (brief-supplied here)" — 2026-12-10 (file date; code read 2026-12-12) —
  `tests/test_fill23_claim_to_land_1210.py:148-152`
- S9 (tool): dated-source definition and the `dated/oldest/reference` summary —
  2026-12-12 (code read) — `tools/study_freshness_check.py:1-20, 100-140`
- S10 (tool): the existing open-row aging module and the landed-per-hour reader —
  2026-12-12 (code read) — `superleader/fleet_aging.py:1-30`,
  `superleader/fleet_rate.py:1-30`
- S11 (tool): the `row_done` carrier and its "missing events path writes
  nothing" rule — 2026-12-12 (code read) — `superleader/landing_events.py:1-20`,
  `superleader/events.py:70-100`
- S12 (tool): the full-suite re-run on this base: 5093 passed, 4 skipped, 312
  xfailed, exit 0 — 2026-12-12 — `python3 -m pytest -q`, this run
- S13 (method): the two prior generations of this seat's own audit lineage, whose
  READY blocks refused the sha and whose rank 1 first asked for the stamp —
  2026-12-12 — `studies/git36-wave191-landing-1212.md:277-300, 396-401`,
  `studies/git36-wave204-landing-1212.md:233-241, 296-309, 463-473`
- S14 (method): the closest sibling audit (wave208, six commits, offsets
  157-179 s, a 97.28% service share and a placeholder READY block) — 2026-12-12 —
  `studies/git12-wave208-landing-1212.md`
- S15 (method): the in-tree record that `tools/test_study_door.py` is absent and
  the embedded STUDY note is the FIRST-GO record — 2026-12-12 (code read) —
  `tests/test_fill12_cohort_completion_1210.py:93`

Dated sources inside their class: S1-S15 = 15. Interval, ordering, median,
mean and share arithmetic over the dated G+B clocks above is proven math,
flagged here and excluded from that count. Hub claim/SEEN/READY instants and the
board's own note text are n/p wherever graded above; no number rests on an
invented timestamp.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave218-landing-1212.md` -> the exact count is on the READY line
  below (>=5 required; the evidence and source tables carry 15 dated sources).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git36-wave218-landing-1212.md` -> exit 0, no STALE line (every dated
  source 2026-12-09..2026-12-12, reference 2026-12-12).
- Audited payload re-run (E14/E15/E16): freshness `dated=17 oldest=2026-12-09
  reference=2026-12-12` reproduces its claim; full suite reproduces its claim
  `5093 passed, 4 skipped, 312 xfailed`; `grep -cE` on the blob = 43 against its
  claimed 37; its brief-CHECK line names no count.
- READY sha (E6/E7): `git cat-file -t 883b45e58a432012c882ea69efd15c2593a21edb`
  -> "could not get object info" / "Not a valid object name"; the sha is in no
  object and in no ref; neither local nor remote `burst/t_261212170054171d9d`
  exists.
- Identity recipe (E11): 4/4 rows — `--all --grep` = 1, ancestor of HEAD, 1 file,
  blob at commit = blob at HEAD (git42 155, git37 205, git40 524, git36 473
  insertions).
- Derived-number audit (stdlib, this run): wave commit span 33 s; note span
  10 s; gaps 10/14/9 s; offsets 187/180/170/164 s; filing ages 8274-9596 s;
  filing span 1322 s; audited row filed 17:00:54Z -> artifact stamp 18:57:08Z =
  6974 s -> squash 19:40:50Z = 2622 s -> LANDED 19:43:34Z = 164 s; stamp->LANDED
  2786 s; service 9760 s; cycle 1056+9760 = 10816 s, service share 90.24%;
  READY->LANDED bound [164, 2786] s; LANDED->probe 727 s; probe->refill
  filing 148 s. All match the tables above.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`,
  exit 0 (this run, on this base before this row's commit; see also S12/E16).

## READY note (for row t_261212195809230e78)

READY at 2026-12-12T21:22:55Z UTC (`date -u`, measured this session before the
commit) | by git36 | branch `burst/t_261212195809230e78` | sha = the commit
whose content is this study as written, the branch head at the READY note (a
commit cannot carry the sha of the commit that contains that stamp, so the
LANDED sha is n/m until the supervisor squashes; recover it with the identity
recipe — one `--all --grep` hit on the row id, ancestor of HEAD, one file, blob
equality at HEAD).

Only `studies/git36-wave218-landing-1212.md` added by this row. CHECK output:
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git36-wave218-landing-1212.md` = 70 >= 5; freshness
`python3 tools/study_freshness_check.py studies/git36-wave218-landing-1212.md`
exit 0 (`dated=21 oldest=2026-12-09 reference=2026-12-12`, no STALE line; 70 date
lines, 76 occurrences); full suite `python3 -m pytest -q` last line:
`5093 passed, 4 skipped, 312 xfailed` (exit 0).

## FILES

- studies/git36-wave218-landing-1212.md (new; only file changed on this branch)