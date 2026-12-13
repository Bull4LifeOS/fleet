# git25 wave231 landing 1212: row t_2612121930168f24d9 filed 2026-12-12T19:30:16Z -> SEEN+READY (hub, combined second) 22:02:14Z -> squash `0340e38` 22:10:53Z -> LANDED note 22:14:49Z — READY->LANDED 755 s (519 s + 236 s), #3/12 in the first-parent drain and #3/11 in the allocated flips, first-try at landing; the agent-side first commit `a808bfd` named in the payload is not an object in this clone, so the READY sha survives only as payload text (tier P), while the hub second rescues the latency the wave216 cut had to refuse

Study date: 2026-12-13
Seat: git25 · This row: t_2612122219348e4e9c (SL-GOAL fill11, cycle231 replacements, stem `SL-GOAL study git25-wave231-landing-1212 [fill11]`) · Audited row: t_2612121930168f24d9 (SL-GOAL fill19, cycle216 replacements) · Slug: `git25-wave231-landing-1212`

Files: studies/git25-wave231-landing-1212.md (new, this file only)

Topic, in the brief's own words: "git25 -> studies/git25-wave231-landing-1212.md —
t_2612121930168f24d9 done 22:14:49Z (SEEN+READY todo 22:02:14Z) [fill19]."
The brief adds the standing audit for every seat: the row note chain
(claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
FIX-rounds, then >=5 dated sources and a ranked fleet lesson. This file owns
git25's seat in the eleven studies for the seats zeroed by the 22:14Z landing
wave (leader probes 22:14:18Z and 22:16:43Z reading OPEN=0, brief tier B).
The audited row is this seat's own fill19 study row: its payload is the
landing study `git25-wave216-landing-1212`, which itself audited the previous
landing row in this seat's chain, so this row is the next link — the audit
chain is now three deep (wave204 payload -> wave216 audit -> this wave231
audit of the wave216 row's own landing).

## STUDY note (FIRST-GO, written before the first edit to this file)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured 2026-12-13T01:18Z), so per in-tree precedent (the audited row's own
payload, lines 24-27) the note ships inside the deliverable and no door pass
is claimed.

- ASKS: one dated-source landing audit of git25's landed row
  t_2612121930168f24d9 (brief `done_at` 22:14:49Z) to a ranked conclusion:
  its note chain with timestamps, the LANDED sha verified (not assumed),
  READY->LANDED latency, first-try or FIX-rounds, its place in the wave231
  drain, >=5 dated sources. Deliverable is the one allocated file; no code,
  no other study touched.
- BEST: extend this seat's own audit chain instead of rebuilding the method.
  The audited row's payload `studies/git25-wave216-landing-1212.md`
  (2026-12-12) holds the tier discipline and the refused-READY precedent;
  the sibling wave231 studies landed this cycle (`git14-wave231` 2026-12-12,
  `git36-wave231` 2026-12-13) hold the drain table and the READY-FIFO
  reading. What is new here: (a) the latency the wave216 cut refused at
  [0 s, 7938 s] becomes a measured point (755 s) because this brief relays
  the combined SEEN+READY hub second — tier-honestly, D arithmetic on
  B+M clocks, never M alone; (b) the agent-side first commit `a808bfd`
  (payload READY text) is measured absent from this clone's object store on
  2026-12-13, so the seat's own winner rule from wave216 (keep the row
  branch/reflog until after the flip) is still unimplemented one wave later;
  (c) first-try splits into agent commits (+580 first, +596 landed) versus
  landed commits (exactly 1) — a distinction the earlier cuts blurred.
- DATA: measured 2026-12-13 in this checkout at HEAD `515968e` (committer
  2026-12-13T01:10:19Z). (a) In-clone clocks (M): `git show -s`/`--stat`/
  `rev-parse`/`merge-base`/`diff`/`log --all --grep`/`for-each-ref` — the
  squash `0340e38` (parent `629e4e1` git13, child `6e65602` git31, tree
  `5d884dd7`, 1 file +596), blob `521bd22a` byte-identical at HEAD, ancestor
  proof, exactly one commit naming the audited row, no ref for the row
  branch, `a808bfd` not a valid object. (b) Brief/hub clocks (B, labelled,
  never invented): SEEN+READY combined second 22:02:14Z, LANDED done_at
  22:14:49Z, the eleven allocated flip seconds, probes OPEN=0. Hub note
  texts (SEEN line, READY by/sha12, LANDED sha/at) are not in this clone —
  refused, not estimated. (c) Payload clocks (P): filed->worktree legs,
  first-commit and checker seconds from the audited row's own file.
  (d) Filing instant (D, row-id decode): 2026-12-12T19:30:16Z; method
  validated 2026-12-10. Every derived value recomputed this session with
  stdlib `datetime` arithmetic.
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a
  tier per cell separating M from B from D from P; (3) verify the LANDED
  squash in git (subject, parent/child, blob, ancestor, one-commit count,
  1-file stat); (4) drain position on both clocks with recomputed lags;
  (5) findings on the rescued latency, the lost agent sha, and the
  first-try split; (6) ranked lessons with a named winner and first
  executable step; (7) checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite; (8) READY note with branch/sha +
  CHECK output; (9) commit only this file.
- DONE-10/10: committed diff lists only this studies file (the pre-existing
  harness `opencode.json` edit, present at freeze, stays unstaged and is
  documented, never committed); evidence table carries row ids + timestamps
  and the LANDED sha with provenance and freeze times; >=5 dated sources in
  class; ranked lessons with winner rule 1 executed first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` passes (>=5); freshness tool exit
  0; full suite green as reported by the checker, with its last line on the
  RESULT line.

Stand-down (done-when 0): checked 2026-12-13T01:19:19Z before writing —
`test -e studies/git25-wave231-landing-1212.md` -> absent;
`git log --all --oneline -- studies/git25-wave231-landing-1212.md` -> 0
commits. No row landed this slug first, so nothing is stood down and this
file is written. Sibling wave231 studies (git3, git13, git14, git19, git31,
git32, git36, git37, git40) already landed in-clone with their own per-seat
slugs; those are sources here, not stand-downs. The brief is readable this
run, so no BRIEF-MIRROR wait applies to this row.

## Question

For git25's landed row t_2612121930168f24d9 — done_at 2026-12-12T22:14:49Z
(B), brief allocation this seat, third allocated flip of the 22:14Z wave —
what is the full note chain that can honestly be reconstructed, is the
landed sha the squash commit in this clone, what are its wave position and
READY->LANDED latency, and was it first-try?

Answer in its own terms: the squash half is fully git-provable (sha
`0340e389aae78a04cf816b3c996728e83cb486b2` verified in-clone: ancestor of
HEAD, blob byte-identical at HEAD, subject carries the row, parent `629e4e1`
git13 and child `6e65602` git31 are the drain neighbours, exactly one commit
in the clone names the row, 1 file +596), and — unlike the wave216 cut on
this seat — the latency is a measured point, READY->LANDED **755 s**
(519 s READY->commit + 236 s commit->LANDED), because the brief relays the
hub SEEN+READY second. The readiness half still decays: the row branch has
no ref in this clone and the payload's READY sha `a808bfd` is not an object
here, so hub READY by/sha12 and the separate SEEN second stay refused (NIC).
The one rule that decides what to do first: **preserve the agent branch
object (or record the pushed tip in the landed commit) until after the
flip, and ship that as a red-then-green check** — the wave216 winner rule,
still open on this seat one wave later (F2).

## Method (provenance tiers; two clocks kept apart)

- M = measured in this clone this session (`git show`/`rev-parse`/`log`/
  `merge-base`/`diff`, `date -u`). Proves object identity and git clocks.
- B = brief/hub relay (this row's brief allocation line and intent block;
  sibling brief-relayed tables where cited). Proves hub seconds only as
  relayed; the note texts themselves are not in the clone.
- D = derived by stdlib `datetime` arithmetic from M/B/P cells in this
  session, or row-id filing decode. Arithmetic is exact; its inputs keep
  their tiers, so a D latency on a B input is labelled as such.
- P = payload text: the audited row's own file at the landed blob states
  agent-side legs (first commit, checker run, its READY paragraph). Text in
  a landed blob is durable but self-reported — never promoted to M.
- NIC = not in clone. A NIC cell is refused, never estimated. n/p in the
  predecessor cut means the same here: not published in brief or clone.

Two clocks are kept apart throughout, following the seat precedent: the
*commit clock* (M, committer seconds in git) and the *hub clock* (B,
SEEN+READY and LANDED note seconds relayed by the brief). A lag is always
named by its endpoints (`READY->commit`, `commit->LANDED`), never as a bare
number whose clocks are left to guess.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed (row-id decode `t_2612121930168f24d9`) | 2026-12-12T19:30:16Z | D | age origin; method validated 2026-12-10 | claim/pickup instant |
| E2 | Claim / pickup (worktree created) | branch created from origin/main @ `6f0e39b` at 2026-12-12T20:46:41Z; dispatch leg 4585 s from E1 | P (payload E13) + R reflog there | the refill wait of this row | the claim note text/second hub-side |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | **NIC for this row**: payload stand-down states the brief was readable this run so the 404/mirror condition does not apply; the wave's BURST-404 rows are git3 and git19 (sibling cut) | P + B-absent | no 404 leg is invented for git25 | any pulse second for this seat |
| E4 | Agent first commit | `a808bfd`, 2026-12-12T21:54:40Z, 1 file +580 (payload CHECK/READY text); **object absent in this clone** (`git show a808bfd` -> unknown revision, 2026-12-13T01:18Z) | P + M-negative | the payload's own claim and its decay | tree/stat/parent of `a808bfd` — unverifiable here |
| E5 | SEEN pytest line | carrier `burst/supervisor.py:537` posts `SEEN: pytest on the branch: <tail> (agent <s>, model <m>)`; payload checker tail: 5093 passed, 4 skipped, 312 xfailed at 2026-12-12T21:56:21Z | M (code) + P (tail) | what a SEEN note contains and the suite result the agent saw | the hub SEEN second (combined only, E6) |
| E6 | READY (hub second; brief states SEEN+READY combined) | 2026-12-12T22:02:14Z; by/sha12 hub text **NIC**; payload READY paragraph: branch `burst/t_2612121930168f24d9`, sha `a808bfd` | B + P | the latency anchor (E10) | separate SEEN second; READY by; hub sha12 |
| E7 | Squash commit on main (landed sha) | `0340e389aae78a04cf816b3c996728e83cb486b2`, committer 2026-12-12T17:10:53-05:00 = 22:10:53Z; parent `629e4e1` (git13, 22:10:46Z); child `6e65602` (git31, 22:10:59Z); tree `5d884dd7`; 1 file, +596 | M (`git show -s`/`--stat`, this run) | identity, order, git clock | — |
| E8 | Payload at squash == at HEAD | blob `521bd22a214006b597c3e77da36c3fa538a4b0d5` (45052 bytes) at `0340e38` and at HEAD `515968e`; `git diff 0340e38 HEAD -- <file>` empty; ancestor check exit 0 | M (this run) | the landed file was never amended after landing | — |
| E9 | LANDED note (done_at; sha carried) | 2026-12-12T22:14:49Z; sha the flip carries is `0340e38` (E7); note text **NIC** | B (brief allocation) + M (sha) | hub flip second and its object | note wording/by |
| E10 | Legs (D on B+M) | READY->commit **519 s**; commit->LANDED **236 s**; READY->LANDED **755 s** (12m35s); checker->hub-SEEN+READY 353 s; first-commit->READY 454 s | D (E4/E5/E6/E7/E9) | the measured latency, endpoints named | a point split of SEEN vs READY inside E6 |
| E11 | First-try evidence | exactly **1** commit in `--all --grep=t_2612121930168f24d9`; brief names no FIX leg for git25; payload shows a second agent commit (+580 -> +596) restating CHECK counts, no FIX note | M + B + P | first-try at landing (F4) | that the agent needed only one commit (it did not — E4) |
| E12 | Batch position | git #3/12 in first-parent drain commits 22:10:42Z-22:12:17Z; hub flip #3/11 of the allocated eleven (22:14:44Z git14, 22:14:47Z git13, **22:14:49Z git25**) | M + B/D | order preserved across both clocks | git1's hub second (12th commit, not allocated) |
| E13 | Age | filed->LANDED 9873 s (2h44m33s); filed->READY 9118 s (92.4% of age); filed->commit 9637 s (97.6%) | D (E1/E6/E7/E9) | where the row's life was spent (F5) | — |
| E14 | Branch survival | no ref `refs/heads/burst/t_2612121930168f24d9` in this clone (`git for-each-ref` grep empty, 2026-12-13T01:18Z); `a808bfd` absent (E4) | M-negative | the wave216 winner rule is still unimplemented (F2) | whether the branch survives on the remote (not read here) |

Freezes (stated, never smoothed): clone HEAD
`515968e353b54325358e1757e39c21c7df61283f`, committer
2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z (M); every M cell above was
read at that HEAD. Audit wall-clock 2026-12-13T01:18:53Z-01:19:19Z (`date
-u`, M). Hub/story freezes (B): leader probes 2026-12-12T22:14:18Z and
22:16:43Z OPEN=0; landing wave flips 22:14:44Z-22:15:21Z; drain commits
22:10:42Z-22:12:17Z (M window measured this session). Every count below is
true at those freezes, not in general.

## Cohort — wave231 drain, this row in context (M order; hub seconds B)

The first-parent window 22:10:42Z-22:12:17Z holds 12 commits (M, this run):
`3a08b5a` git14, `629e4e1` git13, **`0340e38` git25**, `6e65602` git31,
`f7e9a0f` git30, `a117055` git19, `190c64a` git36, `60b43ae` git37,
`bbda4ad` git40, `5ce9b4c` git1, `91db2a8` git3, `3d33a76` git32. The eleven
allocated flips (B) run 22:14:44Z-22:15:21Z in the same seat order, so git
order and hub order agree position-for-position on the allocated eleven —
cross-checked against the sibling drain table (`git14-wave231`, source S4),
whose per-row legs this session recomputed for git25 only (519 s / 236 s /
755 s, D) and found matching. Cohort readings carried from that cut, cited
not re-derived: READY-FIFO concordance 55/55 pairs with filing age
anti-ordering 43/66; the commit->LANDED band falls 242 s -> 184 s because
the commit span (95 s) exceeds the hub span (37 s); twelve commits carry
eight fills, so the wave label names the refill, not the drain. git25's own
contribution to the pattern: it is the only allocated row whose READY rank,
commit rank and flip rank are all exactly #3 (E12), and its 236 s flip lag
is the third-largest of the falling band — position, not seat, prices the
lag on this drain.

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`0340e38` is an ancestor of HEAD `515968e` (M); its subject carries the row
id and slug; `git show --stat` gives exactly 1 file +596, 0 deletions (M);
blob `521bd22a` at the squash equals the blob at HEAD and the diff between
them is empty (M); parent `629e4e1` and child `6e65602` are the git13/git31
drain neighbours at 22:10:46Z/22:10:59Z (M); and `git log --all --grep`
returns exactly one commit naming `t_2612121930168f24d9` (M). The LANDED
sha is therefore identified, not assumed: hub flips `0340e38` at
22:14:49Z (B+M join on row id + slug + payload path).

F2. **The wave216 winner rule is still open on this seat.** The predecessor
cut's winner was "keep the row branch and its reflog until after the flip"
because its audited row's readiness half was unrecoverable in-clone. One
wave later the same decay is measured again for this seat's own landed row:
no `burst/t_2612121930168f24d9` ref exists in this clone and the payload's
READY sha `a808bfd` is not a valid object here (E4/E14, M-negative,
2026-12-13T01:18Z). The squash rewrites the agent tip, and nothing in the
landing path records the pushed tip where a later reader can resolve it.
What rescued this cut is incidental, not structural: the fill11 brief
relays hub seconds (B), which the wave216 brief did not. A reader of only
the clone still cannot verify the agent-side READY.

F3. **Latency is a point here, and the tier honesty is the point.**
READY->LANDED = 755 s decomposes as 519 s (hub READY second to git commit
second, B->M) + 236 s (git commit to hub LANDED second, M->B). It is exact
arithmetic on relayed-plus-measured clocks (D), and it is *not* an
M-only measurement — contrast the wave216 predecessor row, where no hub
READY second was published and the same quantity was refused at
[0 s, 7938 s]. The lesson is about publication, not about speed: relaying
one combined SEEN+READY second per row in the refill brief is what makes
the audit computable at all. The remaining hole is inside E6: SEEN and
READY are posted back-to-back (`supervisor.py:537-538`) but relayed as one
second, so the 353 s checker->READY leg (E10) cannot be split into
SEEN->READY sub-legs from clone evidence.

F4. **First-try at landing; two agent commits; no FIX round.** Landed
first-try rests on searched negatives: exactly one landed commit names the
row (M), the brief names no FIX for git25 (B), and `ready_note` kinds
(READY/LANDED/SEEN/FIX, S6) give FIX an explicit note form whose absence
here is evidence, not silence-by-omission. Agent-side, the payload itself
records the distinction: first commit +580 (`a808bfd`, P), landed file
+596 (M) — the +16 lines are the CHECK-output restatement the payload
describes (its counts moved 50 -> 56 as measured lines were added). A
restatement commit after the checker run is the normal shape of these
rows; calling it a FIX round would be wrong, and calling the row
"one-commit first-try" without the tier split would be equally wrong.

F5. **Where the life was spent: waiting, not landing.** Filed->LANDED is
9873 s; filed->READY is 9118 s of it (92.4%, D); READY->LANDED is 755 s
(7.6%). Inside the pre-READY stretch, the payload's legs (P) are: dispatch
4585 s filed->worktree (E2), then worktree->first-commit 4079 s
(20:46:41Z to 21:54:40Z, D on P inputs),
first-commit->checker 101 s, checker->hub READY 353 s. The landing pass
itself (519 s + 236 s) is the smallest leg of the row's life. This matches
the cohort shape: the drain re-lands rows whose age was accumulated ahead
of SEEN (git14 reading 4, S4), and git25 — filed earliest of the top-three
READYs yet flipping third — is the READY-FIFO mechanism in miniature (F6).

F6. **Order is READY-FIFO on both clocks; git25 is the concordant case.**
READY order (B): git14 21:56:24Z, git13 21:56:41Z, **git25 22:02:14Z**,
git31 22:02:16Z, git30 22:02:23Z... Commit order (M) and flip order (B)
for git25 are all #3 (E12). Filing order would also place git25 near the
front (filed 19:30:16Z, older than git13/git31/git14), so this single row
does not discriminate the queue key — the cohort pairs do (55/55 READY
concordant vs 43/66 filing inversions, S4). Cited as cohort evidence, not
re-derived from one row: a study that claimed the mechanism from its own
row alone would be over-claiming.

## Ranked conclusion (first = do first)

Criteria, in order: (i) does it make the next audit computable from the
clone alone? (ii) does it cost nothing at landing time? (iii) is it already
measured broken (not precautionary)?

1. **Winner — record the pushed tip where the flip can carry it.**
   The lander squash (or the LANDED note) should name the agent branch tip
   sha12 it replaced, or the row branch must survive until after the flip.
   First executable step: a red-then-green check in `burst/` tests that
   feeds a READY branch whose tip is absent from the clone and fails until
   the landed commit body (or LANDED note) carries that tip — green when a
   reader can resolve READY sha -> object from main alone. Measured broken
   twice on this seat (wave216 predecessor, F2; this row, E4/E14): the
   payload READY sha `a808bfd` resolves nowhere in this clone.
2. **Relay SEEN and READY seconds separately in refill briefs.** They are
   posted as two notes back-to-back (`supervisor.py:537-538`, S5); relaying
   one combined second (as here, E6) makes READY->LANDED computable (F3)
   but leaves SEEN->READY unmeasurable in every cut. Cost: one extra
   timestamp per allocation line, already present hub-side.
3. **Grade first-try by landed commits + FIX notes, never agent commits.**
   The +580 -> +596 agent shape (F4) is a CHECK restatement, not a repair
   round. Audit templates should state both counts (M landed grep; P agent
   first-commit) so "first-try" keeps one meaning across seats.
4. **Queue and predict by READY second, not filing age.** Cohort evidence
   (55/55 vs 43/66, S4) plus this row's triple-#3 (F6): the drain is
   READY-FIFO. Filing-age heuristics misprice exactly the old rows (git3,
   git1) that dominate a re-drain's age table.
5. **Never read flip lag as seat speed; compare the spans first.** The
   band direction is decided by commit-span vs hub-span (95 s vs 37 s on
   this drain, S4); git25's 236 s lag is a position effect (E12), not a
   git25 property. Lessons that rank seats by lag without the span check
   will invert on the next drain shape.

## Sources

Tool sources dated within 60 days of 2026-12-13; method sources within
2 years; proven math (interval arithmetic on timestamps) any age, flagged
where used and excluded from the freshness count by the tool's own rule
(dates outside this section are skipped when a Sources heading exists).

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's brief (fill11, cycle231): git25 allocation `t_2612121930168f24d9 done 22:14:49Z (SEEN+READY todo 22:02:14Z)`, probes 22:14:18Z/22:16:43Z, intent/audit standing text | 2026-12-12 | brief-stated (within 60d) — E6/E9/E12 hub seconds |
| S2 | git object store at HEAD `515968e`: `git show -s/--stat 0340e38`, parent/child, blob `521bd22a`, ancestor/diff/grep counts, first-parent window — measured 2026-12-13T01:18Z | 2026-12-13 | tool (within 60d) — E7/E8/E11/E12/E14 |
| S3 | `studies/git25-wave216-landing-1212.md` at blob `521bd22a` (landed in `0340e38` 2026-12-12): E13 refill legs, CHECK/READY paragraphs, stand-down | 2026-12-12 | tool (within 60d) — E2/E3/E4/E5 payload legs |
| S4 | `studies/git14-wave231-landing-1212.md` commit `ba8c4b8` 2026-12-12T23:57:45Z: drain table (git25 row 519 s/236 s/755 s) and cohort readings 1-5 | 2026-12-12 | tool (within 60d) — cohort corroboration, F6 |
| S5 | `burst/supervisor.py:530-541` (last commit `d5cdeba` 2026-12-12T18:03:39Z): pytest tail, `SEEN:` then `READY <branch> <sha12>` posting from `rev-parse HEAD` | 2026-12-12 | tool (within 60d) — E5/E6 carrier, rule 2 |
| S6 | `superleader/ready_note.py:48-65,84-130` (commit `8d95d45` 2026-12-08T18:58:02Z): READY/SEEN format and READY/LANDED/SEEN/FIX parse kinds | 2026-12-08 | tool (within 60d) — E11 FIX absence, E9 kinds |
| S7 | `tools/study_freshness_check.py:4-30` (commit `1a4a4c6` 2026-12-10T19:27:49Z): 60-day tool / 2-year method staleness rule this file is checked under | 2026-12-10 | tool (within 60d) — CHECK section |
| S8 | `studies/git36-wave231-landing-1212.md` commit `bffab25` 2026-12-13T00:26:34Z: independent drain row for git25 (same sha/times) | 2026-12-13 | tool (within 60d) — E12 corroboration |
| S9 | Row-id filing decode (YYMMDDHHMMSS in id), method validated 2026-12-10 per S3 DATA block | 2026-12-10 | method (within 2y) — E1 |

Dated sources inside their class: S1-S9 = 9 (>=5). Interval subtraction on
timestamps (E10/E13/F5) is proven math, flagged here and excluded from that
count by the freshness tool's Sources-section rule.

## Risks

- The hub note texts for this row (SEEN line, READY by/sha12, LANDED note)
  are NIC: if the hub later publishes them with seconds differing from the
  brief relay, E6/E9/E10 would need restating — B inputs are labelled so
  the restatement surface is exact.
- SEEN and READY hub seconds are relayed combined (E6); any claim splitting
  the 353 s checker->READY leg (E10) beyond the two endpoints would be
  invented and is not made.
- `a808bfd` absence is measured in *this* clone at HEAD `515968e`
  (2026-12-13T01:18Z); the object may exist on other clones/remotes not read
  here. The finding is scoped accordingly (E14) — durability for a fresh
  clone is the property the rule protects.
- The pre-existing harness edit to `opencode.json` (1 file, 1+/1-, present
  at freeze, `git diff --stat` at 2026-12-13T01:18Z) is not this row's work
  and is left unstaged; `git status --porcelain` after this row's commit
  shows it plus nothing of mine (same shape as the audited row's payload).
- This study audits a study row: if a later cut finds a FIX note for
  t_2612121930168f24d9 hub-side, F4's first-try would weaken to
  landed-first-try with a hub FIX — the M leg (exactly 1 landed commit)
  would stand regardless.

## CHECK output (measured this session by the checker sub-agent; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git25-wave231-landing-1212.md` -> **40**, exit 0 (checker run on
  the pre-CHECK-edit file; the final-file count is re-measured after this
  edit and restated in the last bullet — edits here add no new date literal
  outside this heading line, so the count is expected to hold).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git25-wave231-landing-1212.md` -> exit 0, verbatim:
  `studies/git25-wave231-landing-1212.md: dated=18 oldest=2026-12-08
  reference=2026-12-13`; selftest `13 of 13`, exit 0.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312
  xfailed in 279.34s (0:04:39)**, exit 0 (checker sub-agent, verbatim last
  line); this study adds no code, so the result is the baseline suite.
- `git status --porcelain` at freeze -> ` M opencode.json` only (measured
  this session); this row commits only the study file.
- Final-file re-measures after this CHECK-output edit: see READY note sha
  commit; brief CHECK and freshness are re-run on the committed file and
  the RESULT line carries the suite pass count.

## READY note (for row t_2612122219348e4e9c)

READY: branch `burst/t_2612122219348e4e9c`; sha `3981323dd49d` (full
`3981323dd49d9b4ae7dba7e0dbbf8bed4f5d8545`) —
the commit that first added this file (a later commit on this row states
that sha here, so this one is not its tip; same shape as the audited row's
payload READY). This row adds only `studies/git25-wave231-landing-1212.md`.
Landing audit (2026-12-12 wave / 2026-12-13 study): git25's audited row
t_2612121930168f24d9 verified in-clone as `0340e38` (ancestor of HEAD
`515968e`, blob `521bd22a` byte-identical at HEAD, subject carries the row,
parent `629e4e1` git13, child `6e65602` git31, 1 file +596); #3/12 in the
drain commits and #3/11 in the allocated flips on both clocks; READY->
LANDED 755 s (519 s + 236 s, D on B+M); first-try at landing (exactly 1
landed commit, no FIX named; agent-side +580 -> +596 restatement split
out); agent READY sha `a808bfd` (payload text) absent from this clone —
wave216 winner rule still open. CHECK outputs above and on the RESULT line.

## FILES

studies/git25-wave231-landing-1212.md (new — this row's only changed file)
