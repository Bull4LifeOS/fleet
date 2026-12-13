# git16 wave257 landing 1212: audited row t_261213034219afc1fc done 04:01:55Z — fill7e replacement study for seat zeroed by the 04:01-04:02Z sweep; its brief quotes no SEEN+READY for git16, and four sibling relays are the previous wave's seconds

Study date: 2026-12-13

Slug: `git16-wave257-landing-1212` · Seat: git16 · This row: `t_261213041018441ccf`
(SL-GOAL fill7e, cycle257 replacement; filed 2026-12-13T04:10:18Z by row-id decode) ·
Subject row: `t_261213034219afc1fc` (SL-GOAL fill23, cycle255 replacement; the row that
wrote `studies/git16-wave255-landing-1212.md`; hub `done_at` 2026-12-13T04:01:55Z per
this row's brief, which quotes no SEEN+READY second for git16) · Landed sha:
`3eaa10b2e0751f99216d302f95fac9c1a82e6182` (git-measured squash; ancestor of HEAD at
this freeze; blob-equal)

FILES: studies/git16-wave257-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git16-wave257-landing-1212.md` -> ABSENT before this write (directory listing
and glob this run: no `*wave257*` entry under `studies/`);
`git log --all --oneline -- studies/git16-wave257-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. This row's brief is readable in
full (allocation for git16, done second, FILES, Done-when, CHECK present), so the KEEP
rule's "wait for BRIEF-MIRROR" is not triggered for this row.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(`git status --short` at this session's first measurement, before any edit by this row,
already showed ` M opencode.json`). It is not this row's work, stays unstaged, and is
never committed by this row; the commit below adds this study file by explicit path only
(the same pre-existing state the wave255 audit recorded for its seat).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (only
`tools/study_freshness_check.py` exists in `tools/`). Per house precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git16-wave257-landing-1212.md` answering one question:
  seat git16's just-landed fill23 row `t_261213034219afc1fc` — the row that wrote
  `studies/git16-wave255-landing-1212.md` (this seat's wave255 audit) — flipped done at
  2026-12-13T04:01:55Z in the seven-flip sweep 04:01:47Z-04:02:04Z (leader probes
  04:04:57Z + 04:07:30Z, OPEN=0 each, brief-relayed). What is its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked
  fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row
  ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file
  committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC), freeze-times block,
  blob-equality proof and scored ranked lessons come from this seat's own
  `studies/git16-wave255-landing-1212.md` (2026-12-13, the subject row's payload). The gaps
  only this file fills: (1) this brief quotes no SEEN+READY second for git16 at all, so its
  READY->LANDED can only be published as a band anchored on the payload's own checker
  freeze; (2) the four fill23 sibling relays it does quote (git17 03:10:24Z, git29
  03:12:17Z, git42 03:11:57Z, git50 03:10:49Z) are byte-identical to those seats' *previous*
  (fill22) READY seconds recorded in their landed wave255 payloads, and every one precedes
  its fill23 row's filed decode (03:42:21Z-03:42:44Z) — impossible as this wave's READY
  seconds, so the 2784-2936 s READY->squash legs they imply are rejected, never pooled;
  (3) squash order equals done order for the whole seven-seat sweep (7/7, M+B).

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `aa0879d1` (committer
  2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z; wall freeze `date -u`
  2026-12-13T05:04:26Z). Git: landing squash `3eaa10b2e0751f99216d302f95fac9c1a82e6182`
  (author == committer, 2026-12-12T22:58:52-05:00 = 2026-12-13T03:58:52Z; parent
  `a9fd428d9677c70b6a2b6798f95425a6b81dd029`; 1 file
  `studies/git16-wave255-landing-1212.md` +372 -0; blob
  `968bce91290fd9e69431f114e9fdc9914fc12bb2` equals HEAD's blob for that path; ancestor of
  HEAD; exactly one commit in `--all` names the subject row id; subject branch
  `burst/t_261213034219afc1fc` -> 0 refs). Payload checker freeze 2026-12-13T03:52:17Z at
  HEAD `d55de4eb` (`studies/git16-wave255-landing-1212.md:341`); its READY line (`:368`)
  names branch `burst/t_261213034219afc1fc` @ `d55de4eb` and labels that sha its freeze
  HEAD. Brief relays (tier B): done 04:01:55Z, no SEEN+READY for git16; sweep window
  04:01:47Z-04:02:04Z over 7 rows; probes 04:04:57Z + 04:07:30Z OPEN=0; scoped landed
  >=1204 (cycle257). Cohort legs computed with stdlib `datetime` from the brief's 7-row
  allocation list plus git squash stamps (M) for all seven. Code read this run (M):
  `notes_of` still drops the event `at` (`burst/supervisor.py:102-106`, the docstring at
  `:103` promises it); the push path posts `SEEN: pytest on the branch: ...` and
  `READY <branch> <sha12>` (`burst/supervisor.py:537-538`).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor,
  subject, diff stat, blob equality, single-commit negative for FIX, branch-ref count,
  payload-sha identity); (3) decode each cohort row id and bracket every relayed READY
  second against filed <= READY <= squash before computing any leg — a relay that fails
  the bracket is named stale, never pooled; (4) publish git16's READY->LANDED as a band
  (floor squash->done, ceiling done minus payload checker freeze), never a bare point;
  (5) test squash-order == done-order over all seven; (6) score the ranked fleet lessons on
  the seat's kept weights (correctly summed here); (7) checker sub-agent runs the brief
  CHECK, the freshness tool and the full suite, output recorded below; (8) commit only
  this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha `3eaa10b2`, ranked conclusion
  first = do first, READY->LANDED priced as band, stale sibling relays rejected with the
  bracket arithmetic shown, first-try stated as a bounded negative, only this file added
  (pre-existing `opencode.json` excluded), full suite green with its pass count on the
  RESULT line.

## Question

Seat git16's subject row `t_261213034219afc1fc` — the fill23 row that wrote the wave-255
landing audit — was flipped done on the hub at 2026-12-13T04:01:55Z, one of seven flips
inside 17 s that zeroed seven seats (leader probes 04:04:57Z and 04:07:30Z, OPEN=0 each,
brief-relayed). Unlike the sibling lines, its allocation quotes no SEEN+READY second.
What legs are repo-provable, how wide is its READY->LANDED band, was it first-try, are the
sibling READY relays usable, and what should the fleet do first so the next wave is
measured honestly?

Answer: The landed content is stable on main (squash
`3eaa10b2e0751f99216d302f95fac9c1a82e6182`, ancestor of HEAD, blob-equal). READY->LANDED
is a band [183 s, 578 s] (floor squash->done; ceiling done minus the payload's checker
freeze), because the brief quotes no READY second for git16 and `notes_of` still drops
the hub note `at`. First-try holds as a bounded negative: exactly one commit names the
row and no FIX is relayed. New this wave: the brief's four fill23 READY relays are the
previous wave's seconds carried per seat — each precedes its own row's filing — and must
be rejected rather than turned into 46-49 minute waits; and squash order equals done
order for all seven seats (7/7, M+B). The readiness half is still posted by the push path
and still unreadable in-clone, because `notes_of` drops the note `at` — the same cut the
wave-239, wave-247, wave-251 and wave-255 studies ranked first, re-read open at this
freeze.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:42:19Z (D, row-id decode `t_261213034219afc1fc`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted (B/NIC)
- Payload session freeze: 2026-12-13T03:52:17Z (P, the landed payload's own checker-freeze
  declaration at `studies/git16-wave255-landing-1212.md:341`, HEAD `d55de4eb`; wall freeze
  `2026-12-13T03:49:27Z` at `:137-138`)
- SEEN+READY: not quoted for git16 (B, absence measured in this row's brief allocation)
- Landed squash commit `3eaa10b2`: 2026-12-13T03:58:52Z (M; committer stamp
  2026-12-12T22:58:52-05:00 converted)
- Subject hub `done_at`: 2026-12-13T04:01:55Z (B)
- Leader zero-open probes: 2026-12-13T04:04:57Z and 2026-12-13T04:07:30Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T04:10:18Z (D, row-id decode `t_261213041018441ccf`)
- This worktree HEAD: `aa0879d1` (committer 2026-12-13T04:44:37Z), wall freeze
  2026-12-13T05:04:26Z by `date -u`

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock; **D** =
row-id decode; **P** = payload-quoted; **NIC** = not in this clone, named and never filled.
The board is not in this clone (`.gitignore` excludes `.superleader/`), so no board second
is recomputed and no hub-side second is invented.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:42:19Z | D | The row existed by this instant | When git16 actually claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | NIC seconds (ordering only) | NIC | Board events are outside the clone and `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) | Any hub-side second for this row |
| E3 | SEEN note | Posted by the push path with the branch's pytest tail line, agent seconds, model (`burst/supervisor.py:537`) | M (code) | The SEEN note exists hub-side in that form | Its second and text for this row (NIC); the brief quotes none for git16 |
| E4 | READY note: at / by / sha | at: not quoted in this brief for git16 (absence, B); by = push path (code, `:538` posts `READY <branch> <sha12>`); sha: payload READY line names `d55de4eb` (`studies/git16-wave255-landing-1212.md:368`) and labels it that row's freeze HEAD, i.e. the base commit, not the branch tip | B + M (code+P) | The row reached READY before its squash; the payload sha is identified as freeze base, not tip | The READY second and pushed tip sha (NIC) |
| E5 | Payload session freeze | 2026-12-13T03:52:17Z, declared by the landed blob (`studies/git16-wave255-landing-1212.md:341`) | P | Content was final by then; READY cannot precede it in the audit ordering | That the READY push happened then — it did not (E4) |
| E6 | READY->squash leg | Bounded by E5 -> squash: <= 395 s (2026-12-13T03:52:17Z -> 03:58:52Z) | D on P+M | The landed wait after the checker freeze was at most 395 s | A point READY second in-clone; any pass-start instant |
| E7 | Landed squash commit `3eaa10b2` | 2026-12-13T03:58:52Z, author == committer, parent `a9fd428d`, +372 -0, 1 file | M | The content main carries; the squash subject names the subject row id | The branch-tip sha or its committer clock (pruned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T04:01:55Z | B | Flip instant; squash->done 183 s (derived M+B) | The LANDED note's own `by` and text (NIC) |
| E9 | READY->LANDED | Band [183 s, 578 s] (floor squash->done; ceiling done minus payload checker freeze) | D on P+M+B | Published only as a band; no point exists in-clone | Any single READY->LANDED point for this row |
| E10 | First-try / FIX rounds | Exactly 1 commit in `--all` names the row; 1 commit touches the slug; no FIX relayed in brief | M + B | Bounded negative: landed first-try-in-evidence, no FIX round after READY | A hub-side PASS on FIX history |
| E11 | Payload blob identity | Blob `968bce91` at `3eaa10b2` == at HEAD freeze `aa0879d1` | M | The text cited in this study is the landed text, unchanged | Any edit on the pruned tip after the push |
| E12 | Age decomposition | Filed 03:42:19Z -> payload checker freeze 03:52:17Z = 598 s; freeze -> squash 395 s; squash -> done 183 s; filed -> done total 1176 s | D on D+P+M+B | The row's life was half pre-freeze work (50.9%); the READY->done band ceiling (578 s) is at most 49.1% of its life | When the seat actually started within the pre-freeze leg |
| E13 | Wave position + zero probes | Brief done-order: 4th of 7 flips (window 04:01:47Z-04:02:04Z, span 17 s, min/max of the brief's 7-allocation list); probes 04:04:57Z + 04:07:30Z OPEN=0; this row filed 04:10:18Z | B + D | Seat zeroed mid-sweep; refill row filed 168 s after probe 2, 494 s after the last flip | Squash order beyond this clone's seven (not re-measured here) |
| E14 | Row branch survival | 0 refs for `burst/t_261213034219afc1fc` in this clone; `--all` grep still returns the squash | M | The branch is gone here; the squash is the surviving object | That the objects never existed — they may live in another clone |
| E15 | Sibling READY relays stale | git17/git29/git42/git50 relays (03:10:24Z / 03:12:17Z / 03:11:57Z / 03:10:49Z, B) each precede that seat's fill23 filed decode (03:42:21Z / 03:42:28Z / 03:42:37Z / 03:42:44Z, D) and match that seat's fill22 READY second as recorded in its landed wave255 payload (e.g. `studies/git17-wave255-landing-1212.md:1,65`) | B + D + P | The four relays are the previous wave's per-seat values carried over, not this wave's READY seconds; any leg from them is invalid | This wave's true READY seconds for those seats (NIC; bounded by their payload freezes -> squash) |

## Derived intervals (stdlib `datetime` from E1-E15; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> payload checker freeze | 03:42:19Z -> 03:52:17Z | **598** |
| payload checker freeze -> landed squash | 03:52:17Z -> 03:58:52Z | **395** |
| landed squash -> hub done | 03:58:52Z -> 04:01:55Z | **183** |
| READY->LANDED band ceiling (done minus freeze) | 03:52:17Z -> 04:01:55Z | **578** |
| filed -> LANDED (total) | 03:42:19Z -> 04:01:55Z | **1176** |
| LANDED -> probe 1 / probe 2 | 04:01:55Z -> 04:04:57Z / 04:07:30Z | **182 / 335** |
| probe 2 -> this row filed | 04:07:30Z -> 04:10:18Z | **168** |
| sweep done span (7 flips, brief min/max) | 04:01:47Z -> 04:02:04Z | **17** |
| sweep squash span (7 squashes, M) | 03:57:47Z -> 03:59:20Z | **93** |

Pre-freeze share of the filed->done total: 598 / 1176 = 50.9%. The landed tail
(READY->done) is bounded by [183 s, 578 s] — at most 49.1% of the row's life, and the
squash->done leg alone (183 s, 15.6%) is the only point on it. Because no READY point is
quoted for git16, no READY->squash point is published either; E6 is a ceiling.

## Cohort legs (seven-seat sweep; READY relays bracket-checked before any leg)

Squash stamps are git-measured (M) for all seven seats in this clone; done seconds are
brief-relayed (B). Squash order equals done order 7/7: git2, git8, git29, git16, git50,
git42, git17. A READY relay is used only if it passes filed (D) <= READY (B) <= squash
(M); the four fill23 relays fail the left bracket (E15) and contribute no READY leg.

| Seat | Filed (D) | SEEN+READY relay (B) | Squash (M) | Done (B) | Squash->done s | READY->done s |
|---|---|---|---|---|---|---|
| git2 | 03:21:34Z | 03:38:38Z (sha `c29195a6`, B) | 03:57:47Z | 04:01:47Z | 240 | 1389 |
| git8 | 03:21:35Z | 03:39:18Z (sha `52a9e3d6`, B) | 03:58:18Z | 04:01:50Z | 212 | 1352 |
| git29 | 03:42:28Z | 03:12:17Z — STALE (E15) | 03:58:41Z | 04:01:52Z | 191 | NIC (relay rejected) |
| git16 | 03:42:19Z | not quoted | 03:58:52Z | 04:01:55Z | 183 | band [183, 578] |
| git50 | 03:42:44Z | 03:10:49Z — STALE (E15) | 03:59:00Z | 04:01:59Z | 179 | NIC (relay rejected) |
| git42 | 03:42:37Z | 03:11:57Z — STALE (E15) | 03:59:15Z | 04:02:01Z | 166 | NIC (relay rejected) |
| git17 | 03:42:21Z | 03:10:24Z — STALE (E15) | 03:59:20Z | 04:02:04Z | 164 | NIC (relay rejected) |

The two bracket-valid READY legs (git2 1389 s, git8 1352 s; READY->squash 1149 s /
1140 s) carry READY shas (`c29195a63bf2`, `52a9e3d6b21d`) that do not resolve in this
clone (measured: `git rev-parse` -> unknown revision), so they stay tip-NIC (§Risks).
Had the four stale relays been pooled naively, they would have reported READY->done
2975-3100 s and READY->squash 2784-2936 s — waits of 46-52 minutes that contradict those
rows' own payload freezes (03:48:41Z-03:49:48Z, P, in their landed wave255 files). They
are excluded here, named in E15, never averaged in.

## Findings

1. **PASS-EQUIV holds for the landed squash: `3eaa10b2` blob == HEAD blob for
   `studies/git16-wave255-landing-1212.md`**
   (`968bce91290fd9e69431f114e9fdc9914fc12bb2` both sides, measured this run). The subject
   row wrote the wave-255 study; this cut audits that audit, and the landed content is
   byte-for-byte what main carries (E7, E11).

2. **The readiness half is posted, then unreadable here — and this wave, unquoted.**
   The push path posts the SEEN pytest line and `READY <branch> <tip sha12>`
   (`burst/supervisor.py:537-538`), yet `notes_of` (`:102-106`) drops the event `at` its
   docstring promises — and this brief quotes no READY second for git16 at all. So this
   row's READY->LANDED exists in-clone only as the [183 s, 578 s] band (E9). Same cut
   checked in wave-239, wave-247, wave-251 and wave-255; code re-read this run at HEAD
   `aa0879d1` shows it still open (M) (E2-E4).

3. **Four sibling READY relays are the previous wave's seconds.** git17 03:10:24Z, git29
   03:12:17Z, git42 03:11:57Z and git50 03:10:49Z match, to the second, those seats'
   fill22 READY seconds as recorded in their landed wave255 payloads (e.g.
   `studies/git17-wave255-landing-1212.md:1`), and each precedes its fill23 row's filed
   decode by ~30 minutes. A READY second cannot precede the row's filing, so these are
   carry-overs keyed by seat, not readings keyed by row (E15). Unchecked, they fabricate
   a 2784-2936 s READY->squash cluster that looks like a slow lander and is not.

4. **FIFO through the flip, 7/7.** Squash stamps (M) and done relays (B) for git2, git8,
   git29, git16, git50, git42, git17 increase in the same order inside a 93 s squash
   window and a 17 s done window (cohort table). This repeats the wave252 study's 15/15
   and the wave255 study's 11/11 FIFO findings on an independent seven-seat wave
   (E8, E13, cohort table).

5. **The wait is short once the stale relays are removed.** For the subject, checker
   freeze -> squash is at most 395 s and squash -> done is 183 s; for the two
   bracket-valid legs, READY->squash is 1140-1149 s. The sweep itself drained in 93 s of
   squash stamps. Nothing in-clone records a pass start or cadence, so neither
   "the lander waited ~19 minutes" (git2/git8 relays) nor "the lander is fast" (93 s
   window) can be priced as phase wait vs queue drain from this evidence (E6, F3).

6. **The payload sha again names the base, not the tip.** The wave255 payload's READY
   line (`studies/git16-wave255-landing-1212.md:368`) names
   `burst/t_261213034219afc1fc` @ `d55de4eb` and labels that sha HEAD at its freeze. As
   in wave-251's and wave-255's own audits, a resolvable sha in a READY line therefore
   does not identify the pushed tip; without the tip mapped to the squash, the READY leg
   cannot close in-clone and the band in E9 is the honest form (E4, E9).

7. **First-try is a bounded negative.** Exactly one commit in `--all` names the subject
   row and exactly one touches the slug; the brief relays no FIX. With the branch pruned
   (0 refs, E14), "no FIX round" is first-try-in-evidence, never a hub-side PASS (E10).

## Ranked fleet lessons (scored; winner first = do first)

Scores 1-5 per criterion; weights truth 0.40 / meas 0.30 / cost 0.30 (this seat's kept
weights from wave-239/247/251/255, so wave studies stay comparable; sums recomputed
correctly here). Score = weighted sum.

| Rank | Lesson | truth | meas | cost | Score | Why this rank |
|---|---|---|---|---|---|---|
| 1 | **Keep the note `at` in `notes_of`** — the field the docstring already promises and the comprehension drops (`burst/supervisor.py:102-106`) | 5 | 5 | 5 | **5.00** | F2/E4/E9: SEEN and READY are already posted (`:537-538`); with `at` retained this row's READY->LANDED is a point hub-side and never needs a branch to survive or a brief to quote it. One comprehension line plus a red test. Ranked first by wave-239, wave-247, wave-251 and wave-255 too; code re-read this run shows it still unfixed, so the cut compounds every wave. |
| 2 | **Bracket-check every relayed READY second and key relays by row, never by seat** (`filed <= SEEN+READY <= squash`, else reject and name it stale) | 5 | 5 | 4 | **4.80** | F3/E15: four of seven allocation lines this wave relay the previous wave's per-seat seconds — impossible before filing — and would have been pooled into a phantom 46-52 minute lander wait. The bracket is three comparisons on numbers the brief generator already holds; it costs a generator-side assert, not a migration (cost 4, not 5, because that generator is hub-side and NIC in this clone). |
| 3 | **Log the drain pass cadence and squash sequence** (pass start + per-row squash stamp order; alarm on a start-gap past the measured ceiling) | 4 | 5 | 4 | **4.30** | F4/F5: squash order == done order 7/7 and the seven squashes span 93 s, but no pass start exists in-clone, so the window cannot be priced as phase wait vs drain. The squash stamps already exist in git; the pass-start line is the missing half. |
| 4 | **Stamp the squash sha + committer clock into the LANDED note, or flip in the same pass as the squash** | 4 | 4 | 4 | **4.00** | F4: squash->done (183 s here, 164-240 s for the seven) stays a B+M pairing while the squash stamp is M; stamping turns the flip column M+M for the whole sweep and makes the FIFO check above pure-git. It repairs a column, not the trail — hence rank 4. |
| 5 | **Flag stale-ready outliers instead of pooling them** (report band + named tail; alarm past 2x the bracket-valid median) | 3 | 4 | 4 | **3.60** | F3/F7: pooling the four stale relays would move the sweep's apparent READY->done mean by ~25 minutes; the two bracket-valid legs (1352 s, 1389 s) are the only poolable points this wave. Cheap reporting rule, but it only diagnoses — ranks 1-2 prevent. |

**DO THIS FIRST (rule 1):** keep `at` in `notes_of` — the comprehension at
`burst/supervisor.py:104-105` drops the field the docstring at `:103` promises. Red test
first on a synthetic row: events with `{'by','at','data'}`, assert `notes_of` returns the
`at` unchanged (red today — dropped, re-read this run); then keep it (green). It ranks
above the bracket-check because the bracket-check guards a relay, while the `at` field is
the reason no READY point exists in-clone for any audited row even when the relay is
honest — this wave it is the difference between a band and a point for the subject row.

### First executable step (follow-up builder row)

1. **Red first:** a test with a fake-board fixture (events with `by`, `at`, `data.note`)
   asserting `notes_of` returns each note's `at` unchanged. Watch it fail today (F2).
2. **Wire rule 1:** keep `at` in the comprehension; land it green.
3. **Then the bracket (rank 2):** in the brief generator, assert per allocation line
   `filed_decode <= relayed_SEEN_READY <= squash_stamp_or_now` and fail the brief loudly
   (name the seat + both seconds) instead of relaying a carried-over value; git16's
   honest omission this wave is the model — quote nothing rather than a stale second.
4. **Verify:** the new test, then `python3 -m pytest -q` full; proven at the next wave
   freeze when a sibling study can quote READY->LANDED as an in-clone point, not a band,
   and no allocation line carries a pre-filing READY second.

## Sources (>=5 dated; tool 60 d / method 2 y age classes per `tools/study_freshness_check.py:1-8`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill7e brief — allocation, subject done second (no SEEN+READY quoted for git16), sibling relays, sweep window, two recount probes, context rows, CHECK (2026-12-13) | 2026-12-13 | row `t_261213041018441ccf` brief | tool (60 d) | E4/E8/E13/E15; always labelled B |
| S2 | Landing commit replay in-clone (committer clock, parent, subject, numstat, blob, ancestry) | 2026-12-13 | `3eaa10b2e0751f99216d302f95fac9c1a82e6182` (`git show`/`rev-parse` this run) | tool (60 d) | E7/E11; F1 |
| S3 | The landed payload itself, cited as text (checker-freeze line 341; READY line 368) | 2026-12-13 | `studies/git16-wave255-landing-1212.md`, blob `968bce91` == HEAD | tool (60 d) | E5; F6 |
| S4 | Push-path + note-reader code, re-read this run (pushes SEEN/READY; drops `at`) | 2026-12-13 | `burst/supervisor.py:102-106, 537-538` (HEAD `aa0879d1`, 2026-12-13) | method (2 y) | E2/E3/E4; F2; rank 1 |
| S5 | Sibling wave255 payloads: each seat's fill22 READY second in its own landed title/body — the carry-over source for E15 | 2026-12-13 | `studies/git17-wave255-landing-1212.md:1,65` (same form in git29/git42/git50 wave255 payloads) | tool (60 d) | E15; F3; cohort relays |
| S6 | READY->LANDED latency method (leg decomposition, pooling trap) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2 y) | Leg definitions; E9 form |
| S7 | Row-id decode convention (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` (last commit 2026-12-11) | method (2 y) | E1/E13/E15 filed seconds |
| S8 | Study freshness age classes (tool 60 d / method 2 y) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | tool (60 d) | §CHECK; source classing |

Dated tally: S1-S8 = 8 dated sources inside their classes at 2026-12-13 (oldest 2026-12-10).
Proven math (flagged, any age, not counted):
interval subtraction on labelled clocks; band endpoints from the ordering "content freeze
<= READY <= squash <= LANDED"; leg shares over disjoint legs of one row; sweep span over
one labelled 7-flip window; order-equality over the seven labelled squash/done pairs;
bracket rejection "READY < filed => relay cannot belong to this row".

## Risks and open questions

- **The done second stays B.** A hub read could move it; the squash stamp, blob identity,
  parent, single-commit negative, FIFO order, bracket rejections and code reads are M
  and do not move with it.
- **The band [183 s, 578 s] is only as wide as its anchors.** If the true READY push
  preceded the payload's checker freeze (03:52:17Z), the ceiling widens toward the wall
  freeze (748 s at 03:49:27Z); E9 publishes the band with the checker anchor named so no
  reader depends on a point.
- **The pruned objects may exist elsewhere.** Another clone could hold the branch tip;
  here 0 refs exist. If the tip surfaces, E4 upgrades and the band tightens toward 183 s.
- **`d55de4eb` must not be misread as a tip.** The payload itself labels it freeze HEAD
  (`studies/git16-wave255-landing-1212.md:368`); any future auditor must check the
  resolved object's subject/date, not resolvability alone (F6).
- **git2/git8 READY shas do not resolve here.** `c29195a63bf2` and `52a9e3d6b21d` are
  unknown revisions in this clone (measured this run), so their READY legs stay B+M
  pairings, never M.
- **Whether the SEEN note's pytest tail matches the payload's in-file record is NIC.**
  The push posts the branch's own tail line (`:537`); its text for this row is not in-clone.
- **The stale-relay cause is inferred, not logged.** Exact-second matches to the prior
  wave plus the failed filed bracket prove the values are not this wave's READY seconds
  (E15); whether the generator keys by seat or a human copied the column is NIC in-clone.
- **`opencode.json` is pre-existing harness state.** Modified before this row, stays
  unstaged, never part of the commit below; commit-scope checks exclude it explicitly.

## FILES

studies/git16-wave257-landing-1212.md (new, this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave257-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave257-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213034219afc1fc --oneline` (1 line);
  `git rev-parse 3eaa10b2e0751f99216d302f95fac9c1a82e6182:studies/git16-wave255-landing-1212.md` ==
  `git rev-parse HEAD:studies/git16-wave255-landing-1212.md`;
  `git merge-base --is-ancestor 3eaa10b2e0751f99216d302f95fac9c1a82e6182 HEAD` (exit 0)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:04:26Z at HEAD `aa0879d1`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave257-landing-1212.md
39
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git16-wave257-landing-1212.md
studies/git16-wave257-landing-1212.md: dated=16 oldest=2026-12-10 reference=2026-12-13
# exit 0; no STALE line

$ git log --all --grep=t_261213034219afc1fc --oneline
3eaa10b SL-GOAL study git16-wave255-landing-1212 [fill23] (burst agent git16, row t_261213034219afc1fc)
# exactly one commit names the subject row -> no FIX round (E10)

$ git rev-parse 3eaa10b2e0751f99216d302f95fac9c1a82e6182:studies/git16-wave255-landing-1212.md ; git rev-parse HEAD:studies/git16-wave255-landing-1212.md
968bce91290fd9e69431f114e9fdc9914fc12bb2
968bce91290fd9e69431f114e9fdc9914fc12bb2
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 145.54s (0:02:25)
# exit 0 (checker sub-agent run this session); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213041018441ccf` @ `aa0879d1fec5106a736b54768d82127ce755d83f`
(HEAD at this row's freeze; this worktree's only staged file will be
`studies/git16-wave257-landing-1212.md`). Subject landed sha
`3eaa10b2e0751f99216d302f95fac9c1a82e6182` (git-measured, ancestor of HEAD,
blob-equal). The pre-existing `opencode.json` modification is harness-written environment
config present before this row's first edit; it is outside this row's brief and is not staged.
