# git42 wave257 landing 1212: subject row t_2612130342378236ee — brief-quoted SEEN+READY 03:11:57Z predates its filing by 1840 s and belongs to its audited row; valid chain is filing 03:42:37Z -> squash a8ec925 03:59:15Z (998 s) -> done 04:02:01Z (166 s), filing->done 1164 s, commit order == done order 7/7, only 2 of 7 cohort READYs valid (git2/git8), 4 invalid, 1 unquoted

Study date: 2026-12-13
Seat: git42 · Audited (subject) row: t_2612130342378236ee (SL-GOAL fill23 study
row, cycle255 replacement; its payload is
`studies/git42-wave255-landing-1212.md`) · This (fill7e) row:
t_261213041023703e1b
Slug: `git42-wave257-landing-1212` · File: `studies/git42-wave257-landing-1212.md`
Vehicle landed by the audited row: `studies/git42-wave255-landing-1212.md`
(squash `a8ec925b15c5944eaccbbe1e50a8923bd299878e`, 1 file +363 -0)

FILES: studies/git42-wave257-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (seen at this row's first `git status` on 2026-12-13, before
any edit by this row). It is neither this row's work nor staged by it, as in
`studies/git42-wave255-landing-1212.md:11-14`.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git42-wave257-landing-1212.md` was absent at this row's first look
on 2026-12-13 (file not on disk; brief CHECK grep exit 2;
`git log --all --oneline -- studies/git42-wave257-landing-1212.md` = 0 lines),
so no other row landed this slug first. No stand-down.

## Freeze times (each stated where used, never pooled)

- Subject row filed: 2026-12-13T03:42:37Z (D, row-id decode
  `t_2612130342378236ee`: digits `261213034237`).
- Brief-quoted SEEN+READY for this seat: 2026-12-13T03:11:57Z (B, this row's
  fill7e brief) — **invalid for the subject row** (predates filing by
  1840 s, D); it is the audited row's stamp (see Evidence).
- Landed squash `a8ec925`: committer 2026-12-13T03:59:15Z (M,
  2026-12-12T22:59:15-05:00), parent `4957b954` (git50 squash).
- Subject hub done: 2026-12-13T04:02:01Z (B, this row's fill7e brief).
- Wave257 sweep window: done_at 2026-12-13T04:01:16Z-04:02:04Z (B, brief
  intent); the seven allocated rows span 04:01:47Z-04:02:04Z (B).
- Leader zero-open probes: 2026-12-13T04:04:57Z and 04:07:30Z, OPEN=0 each,
  identical zero-set (B, brief intent); scoped landed >=1204 (cycle257, B).
- This (fill7e) row filed: 2026-12-13T04:10:23Z (D, decode
  `t_261213041023703e1b`).
- This worktree: branch `burst/t_261213041023703e1b` at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` (M); first measured
  2026-12-13T05:04:32Z (`date -u`, this run).

## Provenance key

**M** = measured in git/code this run. **B** = brief-relayed hub clock (no
live board read claimed; hub note instants are not in this clone). **D** =
row-id decode (first 12 digits as YYMMDDHHMMSS UTC) or stdlib `datetime`
subtraction on labelled clocks. **A** = in-artefact text (text is M; the
instant it claims is agent-stated). **NIC** = not in clone, named never
filled.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit git42's just-landed row t_2612130342378236ee (done
  2026-12-13T04:02:01Z per the fill7e brief, which also quotes
  SEEN+READY 2026-12-13T03:11:57Z): verify the note chain (claim/BURST-404
  -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds,
  its place in the seven-seat wave257 sweep, then >=5 dated sources and a
  ranked conclusion (first = do first). Validate the quoted READY second
  against the subject row's filing before using it.
- **BEST:** Extend this seat's own audit chain (wave251 -> wave255 -> this
  file) and the wave256 tier/freeze form; do not rebuild. New here: the
  brief's quoted READY second is provably the *audited* row's stamp, not
  the subject's — the same actor/subject conflation wave255 excluded for
  git32, now present in the fill7e allocation itself for 4 of 7 seats.
  The study therefore brackets the subject's READY->done leg instead of
  pointing it, and makes filing-validation the ranked lesson.
- **DATA:** Measured 2026-12-13 in this worktree: subject squash
  `a8ec925b15c5944eaccbbe1e50a8923bd299878e` (committer
  2026-12-13T03:59:15Z, parent `4957b954b59babfb20065006f26881162030b2cf`,
  tree `af9d4764f70002243765b5cdbc66046066d2af64`, 1 file +363); blob
  `12107b6f705a0cac3cc95616838abe8abf99067f` at squash == blob at HEAD
  `aa0879d1`; squash is an ancestor of HEAD; exactly 1 commit in `--all`
  names the subject row; no local or remote `burst/t_2612130342378236ee`
  ref in this clone. All seven cohort squashes replayed by row-id grep
  (their parents form one sequential chain, see Cohort). Brief-stated
  (B): subject done 2026-12-13T04:02:01Z; quoted SEEN+READY
  2026-12-13T03:11:57Z (no sha quoted for git42); sweep done_at window
  04:01:16Z-04:02:04Z; probes 04:04:57Z + 04:07:30Z OPEN=0; scoped landed
  >=1204 (cycle257). Row-id decodes (D): subject filing
  2026-12-13T03:42:37Z; this row filing 2026-12-13T04:10:23Z.
  `tools/test_study_door.py` does not exist in this clone (measured this
  run), so this embedded note is the FIRST-GO record, as in the landed
  carriers.
- **PLAN:** (1) stand-down + brief CHECK red before write (grep exit 2,
  measured); (2) replay the subject squash (identity, ancestor, blob,
  single-commit negative, ref absence); (3) validate every cohort quoted
  READY second against its row filing and exclude invalid seconds by
  name; (4) compute every leg with stdlib `datetime`, actor/subject
  clocks kept apart, bracketed where the valid READY second is NIC;
  (5) replay the seven-seat cohort (squash order, done order, parent
  chain); (6) ranked conclusion, dated sources, checks re-measured
  after writing via the checker sub-agent.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave257-landing-1212.md`
  >= 5); freshness passes (`tools/study_freshness_check.py`); `git status`
  shows only this studies file added (harness `opencode.json` aside,
  unstaged); `python3 -m pytest -q` passes; evidence table carries the
  invalid READY named and excluded, LANDED sha `a8ec925`, and bracketed
  (never pointed) READY legs for the subject.

## Question

The fill7e allocation lists git42's audited row as t_2612130342378236ee,
done 2026-12-13T04:02:01Z with SEEN+READY 2026-12-13T03:11:57Z — one of
seven seats whose rows burst_lander flipped between 04:01:16Z and
04:02:04Z (2026-12-13), after which leader probes at 04:04:57Z and
04:07:30Z read OPEN=0 identically. That row wrote
`studies/git42-wave255-landing-1212.md`, auditing row
t_261213023642a74a90 whose SEEN+READY was 03:11:57Z
(`studies/git42-wave255-landing-1212.md:5-7`). So: is the quoted READY
second valid for the subject row, what did READY->LANDED cost on clocks
that are valid, was it first-try or a FIX round, and what should the
fleet do first when a brief joins on seat instead of row id?

## Evidence boundary

- **M (measured in git/code 2026-12-13):** squash sha/parent/tree/
  committer time/stat, blob equality, ancestry, commit-name counts,
  ref absence, all seven cohort squash committer times and parent chain,
  relayed-sha resolution failures, brief CHECK red before write.
- **B (brief/hub-stated 2026-12-13):** `done_at` seconds, quoted
  SEEN+READY seconds, sweep window, both probes, scoped landed >=1204.
- **D (decoded/derived):** filing instants from row-id digits; all lags,
  shares, ranks and brackets computed with stdlib `datetime`.
- **NIC (not in clone):** claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE
  seconds and authors, the SEEN pytest tail, any FIX note, the hub
  LANDED note text, the subject's builder commit and its valid READY
  second/sha (none quoted in the allocation for git42). Bounded, never
  pointed.

## Evidence table — subject row `t_2612130342378236ee`, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row decodes to 2026-12-13T03:42:37Z | 2026-12-13T03:42:37Z | D | Row existed at that instant | When git42 claimed it |
| 2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE legs | seconds not in clone, none quoted | NIC (forms M, `burst/supervisor.py:537-538` SEEN/READY push path) | Nothing alone in clone | Brief-mirror lag for this row |
| 3 | SEEN note (`SEEN: pytest on the branch: <tail>`) | valid second NIC; payload claims suite `5093 passed, 4 skipped, 312 xfailed in 95.54s` (`studies/git42-wave255-landing-1212.md:352-355`, A) | A (form M, `burst/supervisor.py:537-538`) | A checker saw green pytest before the payload's READY (supervisor writes SEEN only on `trc == 0`) | The subject row's SEEN second or tail |
| 4 | READY note as quoted in fill7e brief | 2026-12-13T03:11:57Z, no sha quoted | B, **invalid for this row** (form M, `superleader/ready_note.py:48`) | That second belongs to the audited row t_261213023642a74a90 (`studies/git42-wave255-landing-1212.md:5-7`, `:170`); predates subject filing by 1840 s (D) | Any valid subject READY second — NIC, bracketed in Derived intervals |
| 5 | READY stanza in payload | branch `burst/t_2612130342378236ee` correct; own sha deferred ("the sha of the commit landing this file goes on the row note") (`studies/git42-wave255-landing-1212.md:359-363`) | A (text M in blob) | The stanza names its own branch and honestly defers its sha | That any in-artefact sha carries this row's file — the carrying squash `a8ec925` postdates the stanza |
| 6 | FIX round after READY | not in clone; exactly 1 commit in `--all` names this row | NIC, bounded negative (gate blocks land on FIX-after-READY, `superleader/land_gate.py:136-137`) | Landed with no recorded FIX | A per-row FIX count; affirmative first-try |
| 7 | Landed squash `a8ec925b15c5` | committer 2026-12-13T03:59:15Z, parent `4957b954` (git50), tree `af9d4764`, 1 file +363 (`studies/git42-wave255-landing-1212.md`) | M | Squash identity in clone; message names git42 + subject row `[fill23]`; 6th of 7 squashes | Identity vs the READY head (builder NIC, legs 3-4) |
| 8 | Hub LANDED flip (`done_at`) | 2026-12-13T04:02:01Z; rank 6 of 7 allocated rows | B | Wave257 position; squash->done 166 s (D on M+B) | Git identity; note author |
| 9 | Payload persistence | `a8ec925` ancestor of HEAD `aa0879d1`; blob `12107b6f` at squash == blob at HEAD | M | The wave255 study reached the fleet repo byte-stable | Correctness of its content (audited in wave255) |
| 10 | Actor/subject separation | subject READY quoted 03:11:57Z vs audited row READY 03:11:57Z (`studies/git42-wave255-landing-1212.md:5-7`) and subject filing 03:42:37Z | B+M+D | The quoted second is the audited row's, joined on seat git42; pooling it fakes READY->done 3004 s | — |
| 11 | Post-land probes + refill | probes 04:04:57Z + 04:07:30Z OPEN=0; this row filed 04:10:23Z | B+D | Seat zeroed at +176 s, still zero at +329 s; refill filed +502 s after done, +173 s after probe 2 | Leader intent |

## Derived intervals (stdlib `datetime`; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of filing->done |
|---|---|---|---:|
| filing -> landed squash | 03:42:37Z -> 03:59:15Z | **998** | 85.7% |
| squash -> hub done | 03:59:15Z -> 04:02:01Z | **166** | 14.3% |
| filing -> done (total) | 03:42:37Z -> 04:02:01Z | **1164** | 100% |
| valid READY -> done | READY in (filing, squash] -> done | **[166, 1164]** bracket | — |
| ~~READY -> done on quoted stamp~~ | 03:11:57Z -> 04:02:01Z | ~~3004~~ excluded, invalid | — |
| done -> probe 1 / probe 2 | 04:02:01Z -> 04:04:57Z / 04:07:30Z | **176 / 329** | — |
| probe 2 -> this row filed | 04:07:30Z -> 04:10:23Z | **173** | — |

The bracket is the honest form: the subject's valid READY second is NIC
(legs 3-4), so READY->done lies between squash->done (READY at the
squash second) and filing->done (READY at filing). Point-valuing it on
the quoted 03:11:57Z stamp would print 3004 s — a number 1840 s of which
is pre-filing time that never existed for this row.

Prior cycle, same seat as subject (wave255, B+M): filing->READY 2115 s,
READY->squash 955 s, squash->done 274 s, READY->done 1229 s,
filing->done 3344 s (`studies/git42-wave255-landing-1212.md:136-151`).
This cycle's filing->done (1164 s) is 2180 s shorter (D). The payload's
own wall freeze text "measured 2026-12-13 from 03:48:50Z"
(`studies/git42-wave255-landing-1212.md:102`, A) sits 373 s after filing
and 625 s before the squash; it bounds the *study's* measurement start,
not the READY second, and is not used to tighten the bracket.

## Cohort — wave257 allocated seats (7; squash span 93 s, done span 17 s)

Rows sorted by hub done (B). Squash committer (M) converted from git's
`-05:00` stamps. READY validity checked per row: filing <= READY <=
squash <= done. The seven squash parents form one sequential chain
(git8's parent is git2's squash, git29's is git8's, git16's is git29's,
git50's is git16's, git42's is git50's, git17's is git42's; M).

| Seat | Row | Filing (D) | Quoted SEEN+READY (B) | Squash committer (M) | Hub done (B) | filing->done (s) | squash->done (s) |
|---|---|---|---|---|---|---|---|
| git2 | t_261213032134ce8798 | 03:21:34Z | 03:38:38Z sha `c29195a63bf2` valid | 03:57:47Z (`01ca175`) | 04:01:47Z | 2413 | 240 |
| git8 | t_26121303213526c981 | 03:21:35Z | 03:39:18Z sha `52a9e3d6b21d` valid | 03:58:18Z (`d308184`) | 04:01:50Z | 2415 | 212 |
| git29 | t_261213034228eba195 | 03:42:28Z | 03:12:17Z invalid (-1811 s) | 03:58:41Z (`a9fd428`) | 04:01:52Z | 1164 | 191 |
| git16 | t_261213034219afc1fc | 03:42:19Z | not quoted | 03:58:52Z (`3eaa10b`) | 04:01:55Z | 1176 | 183 |
| git50 | t_26121303424403ede4 | 03:42:44Z | 03:10:49Z invalid (-1915 s) | 03:59:00Z (`4957b95`) | 04:01:59Z | 1155 | 179 |
| git42 | t_2612130342378236ee | 03:42:37Z | 03:11:57Z invalid (-1840 s) | 03:59:15Z (`a8ec925`) | 04:02:01Z | 1164 | 166 |
| git17 | t_261213034221b26213 | 03:42:21Z | 03:10:24Z invalid (-1917 s) | 03:59:20Z (`1d13db1`) | 04:02:04Z | 1183 | 164 |

Valid READYs (2 of 7): git2 READY->squash 1149 s + squash->done 240 s =
READY->done 1389 s; git8 1140 s + 212 s = 1352 s (D on B+M). Both quoted
READY shas fail to resolve in this clone (`git cat-file -e` exit 128,
measured this run) and no `refs/remotes/origin/burst/<row>` ref exists
for any of the seven rows, so builder==landed blob equality cannot be
replayed here (contrast wave256, `studies/git24-wave256-landing-1212.md`
E6/E10). Invalid READYs (4 of 7) are each their seat's *audited* row
stamp from wave255 (e.g. git17's 03:10:24Z is audited row
t_26121302362283bc2d's stamp, `studies/git17-wave255-landing-1212.md:4-7`;
git42's 03:11:57Z likewise): pooling them would print fake READY->done
waits of 2975-3100 s. Commit order == squash order == done order 7/7
(0 inversions, D on M+B). The five fill23 rows filed in one batch
(03:42:19Z-03:42:44Z) and their filing->done ages span only 1155-1183 s;
the two fill2 rows filed at 03:21:34Z/03:21:35Z with ages 2413/2415 s —
age here is batch filing time, not seat speed. Wave257 cleared 7
allocated squashes in 93 s on the git clock (M) and 7 allocated hub
flips in 17 s (B); the brief's wider sweep window is 48 s
(04:01:16Z-04:02:04Z, B). No `burst_lander` implementation exists in
this clone, so sweep internals stay NIC; the pass shape is the evidence.

## Findings

1. **The brief-quoted READY second is invalid for the subject row, by
   construction** — 03:11:57Z predates filing 03:42:37Z by 1840 s (D on
   B+D) and is documented as belonging to the audited row
   t_261213023642a74a90 (`studies/git42-wave255-landing-1212.md:5-7`,
   `:170`). The fill7e allocation joined the prior cycle's subject stamp
   onto this cycle's actor row by seat, not by row id. Pooling it fakes
   a 3004 s READY->done wait and a 2838 s READY->squash leg. Exclude by
   name; bracket the valid leg [166, 1164] s.
2. **The conflation is systemic in this allocation, not a git42 typo** —
   4 of 7 quoted READY seconds (git17, git29, git42, git50) predate
   their rows' filings by 1811-1917 s; git16 quotes none; only git2/git8
   (the fill2 rows, filed 03:21Z) quote valid seconds, with shas. A
   cohort statistic computed on the quoted stamps would be 5/7 fiction.
   This is the wave255 git32 lesson (Finding 4 there) recurring at
   brief-generation level: validate filing <= READY <= squash <= done
   per row id before any pooling.
3. **Landed squash verified** — `a8ec925b`, committer 2026-12-13T03:59:15Z,
   parent `4957b954` (git50), tree `af9d4764`, one file +363, message
   names git42 + subject row `[fill23]`. Ancestor of HEAD `aa0879d1`,
   payload blob `12107b6f` identical at squash and HEAD: landed content
   persisted (M). Builder equality is NIC here: no builder commit and
   no remote ref for this row in this clone (legs 3, 7).
4. **Batch filing time, not seat speed, explains the ages** — the five
   fill23 rows filed within 25 s of each other and landed with
   filing->done 1155-1183 s (28 s spread, D); the two fill2 rows filed
   1250 s earlier and show 2413/2415 s. Squash->done is a tight
   164-240 s across all seven with commit order == done order 7/7:
   the lander drained the chain sequentially (parents form one chain,
   M) and stamped position, not per-seat merit.
5. **First-try vs FIX-rounds** — bounded negative: exactly one commit
   in `--all` names this row (the squash), and the gate refuses a land
   when a FIX follows READY (`superleader/land_gate.py:136-137`).
   "Landed without a recorded FIX" is the strongest clone-reachable
   claim; "first try" stays NIC (leg 6).
6. **Probe->refill cadence held under the sweep** — done->probe1 176 s,
   probes identical OPEN=0 153 s apart, probe2->refill filing 173 s,
   done->refill 611 s was wave255; here done->refill is 502 s (B+D).
   The zeroed seat was re-rowed in just over 8 minutes.
7. **Relay completeness moved, not vanished** — wave256 relayed 1 sha
   of 22; wave257 relays shas for the 2 valid READYs (git2, git8) but
   neither resolves in this clone, and the 4 invalid stamps carry no
   sha. The lander demonstrably held every squash (parent chain, M);
   the defect is in what the brief joined and quoted, a format fix.

## Ranked conclusion (first = do first)

1. **Validate every quoted READY second against its row filing (and
   squash) before pooling, and exclude invalid seconds by name** —
   4 of 7 stamps in this allocation predate their filings by
   1811-1917 s and belong to audited rows (2026-12-13, Findings 1-2).
   One check — filing <= READY <= squash <= done, per row id — deletes
   the whole class, including the fake 2975-3100 s waits it invents.
2. **Join landing audits on row id, never on seat** — actor row
   t_2612130342378236ee filed 03:42:37Z; its stamp 03:11:57Z is subject
   row t_261213023642a74a90's. Seat is a role that recurs every cycle;
   row id is the only safe join key (2026-12-13, leg 10).
3. **Quote actor/simultaneous clocks or say NIC — bracket, never point
   a fabricated leg** — subject READY->done is honestly [166, 1164] s
   this cycle (legs 3-4). A bracket that admits ignorance beats a
   point value (3004 s) that launders a subject stamp into an actor wait.
4. **Relay the actor row's READY sha with its second, and state clone
   fetch state before grading it** — git2/git8 shas were relayed but
   resolve to nothing in this clone (exit 128, no remote refs for any
   of the seven, M), so builder==landed replay is clone-relative, as
   wave256 showed in the opposite direction (2026-12-13).
5. **Judge wave position by commit/done order and batch filing time,
   not by filing->done age** — 7/7 order agreement and a 28 s age
   spread inside the fill23 batch (2026-12-13, Finding 4) mean age
   ranks the batch clock. Per-seat speed claims need per-seat legs.
6. **Keep first-try in bounded form** — one commit names the row and
   the gate blocks FIX-after-READY (`superleader/land_gate.py:136-137`),
   so quote "landed without a recorded FIX", never "first try", until
   hub notes are in reach (2026-12-13, leg 6).
7. **Keep the probe->refill loop tight and measured** — 176 s to first
   probe, 173 s probe->filing, 502 s done->refill on 2026-12-13. The
   identical OPEN=0 probe pair is what proves a zero is real.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | This row's fill7e brief allocation: git42 subject row done 04:02:01Z, quoted SEEN+READY 03:11:57Z `[fill23]`; seven-seat allocation with quoted READYs/shas; sweep 04:01:16Z-04:02:04Z; probes 04:04:57Z/04:07:30Z OPEN=0; scoped landed >=1204 cycle257 | 2026-12-13 | data (0d), legs 4, 8, 11, cohort |
| S2 | Git replay this run at HEAD `aa0879d1`: subject squash `a8ec925b` (03:59:15Z, parent `4957b954`, tree `af9d4764`, +363, blob `12107b6f` == HEAD, ancestor exit 0, exactly 1 commit names the row, no local/remote burst ref); all seven cohort squashes + parent chain; git2/git8 relayed shas exit 128 | 2026-12-13 | tool/git (0d), legs 6-9, cohort, Findings 3-4, 7 |
| S3 | `studies/git42-wave255-landing-1212.md` — subject payload (2026-12-13): header/audited row at :3-7, freeze/measured-from text at :102, cohort table at :159-183 (03:11:57Z at :170), intervals at :136-151, suite claim at :352-354, deferring READY stanza at :359-363 | 2026-12-13 | tool (0d), legs 3, 5, 10, Finding 1 |
| S4 | `studies/git17-wave255-landing-1212.md` — audited row t_26121302362283bc2d vs this-row t_261213034221b26213 at :4-7, its SEEN+READY 03:10:24Z stamp | 2026-12-13 | tool (0d), Finding 2 (same conflation, git17 seat) |
| S5 | `studies/git24-wave256-landing-1212.md` — wave256 form: freeze/provenance at :20-45, evidence table at :119-134, clone-relative builder resolution at :244-248, sha-relay 1 of 22 at :261-267 | 2026-12-13 | tool (0d), method, Findings 3, 7 |
| S6 | `studies/git32-wave252-landing-1212.md` — cohort READY second preceding its filing must be excluded before any statistic (title + subject/this-row separation at :3-8) | 2026-12-13 | tool (0d), Finding 2 method |
| S7 | `studies/ready-to-landed-latency-1210.md` — waves end READY waits; 30-min age = look not alarm | 2026-12-10 | method (3d), leg reading |
| S8 | `studies/done-taxonomy-1210.md` — `LANDED.sha != READY.sha` normal on squash path; join on row id | 2026-12-11 | method (2d), leg 7 reading |
| S9 | Code, re-verified this run: `burst/supervisor.py:532-538` (sha, SEEN only on `trc == 0`, then READY); `superleader/ready_note.py:48` `ready()`; `superleader/land_gate.py:110` `decide()`, `:136-137` FIX-after-READY hold; `tools/study_freshness_check.py` (60d tool / 2y method) | 2026-12-13 | tool (0d), legs 2-6, tiers, CHECK |
| S10 | `studies/git2-wave254-landing-1212.md` — this-row (fill2) filing 03:21:34Z decoded at header, subject separation | 2026-12-13 | tool (0d), cohort git2 validity |

Dated tally: S1-S10 = 10 dated sources, all within 60 days of
2026-12-13 (oldest 2026-12-10). Stdlib `datetime` leg arithmetic
is proven math, named and excluded from the tally per the brief.

## Risks

- Hub seconds are tier B: if the brief misstates a done second,
  derived lags shift with it. The invalid-READY finding rests on the
  filing decode (D) cross-checked against wave255's own header (S3)
  and wave256's form (S5): a 1840 s pre-filing gap cannot be a decode
  wobble of seconds.
- The subject's valid READY second/sha and builder commit are NIC:
  READY->done is a bracket [166, 1164] s, and builder==landed blob
  equality cannot be replayed in this clone (no ref, exit 128 class).
  A hub note export could close those legs.
- First-try stays a bounded negative; a hub FIX with no new commit is
  invisible in clone.
- Wave-rate figures (93 s squash span, 17 s allocated done span) rest
  on this sweep's seven allocated seats; the brief window (48 s) is
  wider than the allocated sub-spans and its extra seconds are not
  attributed here. Do not generalise to other waves.
- Filing instants are decoded D: encoding validated for this row-id
  family in prior cycles, not re-proven for these exact ids.

## FILES

One file: `studies/git42-wave257-landing-1212.md` (new, this study only).

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave257-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git42-wave257-landing-1212.md` must exit 0; `git status
--porcelain` shows only this studies file added (plus the pre-existing
unstaged harness `opencode.json`); `python3 -m pytest -q` passes.

## CHECK output (checker sub-agent run, 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave257-landing-1212.md
47

$ python3 tools/study_freshness_check.py studies/git42-wave257-landing-1212.md
studies/git42-wave257-landing-1212.md: dated=14 oldest=2026-12-10 reference=2026-12-13
# exit 0

$ git log --all --oneline --grep=t_2612130342378236ee
a8ec925 SL-GOAL study git42-wave255-landing-1212 [fill23] (burst agent git42, row t_2612130342378236ee)
# exactly one commit names the audited row; blob 12107b6f at a8ec925 == blob at HEAD; ancestor-ok

$ git status --porcelain
 M opencode.json
?? studies/git42-wave257-landing-1212.md

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 185.16s
# exit 0
```

## READY

READY: branch `burst/t_261213041023703e1b`; sha
`76de4c18e40691a15c767ce5d4453f51bcc067ea` — the commit that first
added this file alone (one file, 376 insertions at first add). This
second commit restates that sha (the checker output above was
measured on the pre-restate file). CHECK output above: brief CHECK
**47** >= 5 required; freshness exit 0; full suite **5093 passed,
4 skipped, 312 xfailed** (exit 0). One new file:
`studies/git42-wave257-landing-1212.md`. Audited landed sha
`a8ec925b15c5944eaccbbe1e50a8923bd299878e` (git-measured, ancestor
of HEAD, blob-equal). The pre-existing harness `opencode.json`
modification was left unstaged and is not in either commit.
