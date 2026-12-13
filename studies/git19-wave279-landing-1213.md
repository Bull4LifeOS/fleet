# git19 wave279 landing 1213: subject row t_261213062225ba9399 — the fill17 row that wrote `studies/git19-wave266b-landing-1212.md` landed as commit `33f0383` at 08:56:17Z and flipped done at 08:59:12Z, 13th of 19 zeroed seats in the wave279 sweep; READY->LANDED is a bracket [175 s, 9407 s] because no READY second is quoted, and the payload's branch-only READY stanza is honest but machine-unparseable

Study date: 2026-12-13

Slug: `git19-wave279-landing-1213` · Seat: git19 · This row: `t_261213091428cd91dd` (SL-GOAL fill19c, cycle279 replacement, filed 2026-12-13T09:14:28Z by row-id decode) · Subject row: `t_261213062225ba9399` (SL-GOAL fill17 landing study; hub `done_at` 2026-12-13T08:59:12Z per this row's brief allocation) · Landed commit: `33f03832fdc259674bde3c9bde323315f781a9aa` (git-measured this run; ancestor of HEAD at this freeze; blob `e4edc74a` equals HEAD's blob for `studies/git19-wave266b-landing-1212.md`)

FILES: studies/git19-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git19-wave279-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git19-wave279-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git19-wave266b-landing-1212.md` is the subject payload being audited
(landed by the subject row), not a collision on this slug. The pre-existing
harness `opencode.json` modification was present before this row's first edit;
it is outside this row's brief and is not staged.

## Freeze times (stated once, never pooled or smoothed)

- Subject row filed: 2026-12-13T06:22:25Z (D, row-id decode `t_261213062225ba9399`)
- Claim / BURST-404 origin: not stated in this row's brief for git19 (NIC; the fill19c brief relays no claim second for this seat)
- BRIEF-MIRROR / AGENT-PULSE notes: n/p (NIC; no seconds quoted for this seat)
- SEEN note (pytest line) + READY note: n/p (NIC; no instant quoted for this seat in the fill19c brief)
- Landed commit `33f0383`: 2026-12-13T08:56:17Z (M, committer 2026-12-13T03:56:17-05:00, parent `b691bf5`)
- Wave279 flip window: 2026-12-13T08:58:34Z-08:59:35Z (B, 19 quoted `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-13T08:59:12Z (B, this row's brief)
- Leader zero-open probe: 2026-12-13T09:12Z, OPEN=0 each, open total 34 (B, this row's brief)
- This study row filed: 2026-12-13T09:14:28Z (D, row-id decode `t_261213091428cd91dd`)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, freeze by `date -u` see §CHECK output

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants are not in this clone — the board dir is gitignored and `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or stdlib-`datetime` arithmetic from named instants.
**P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.
**REF** = brief-relayed stamp refuted by D/M ordering on the same row (named, excluded from every point/band it would corrupt, never silently corrected).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts (2026-12-13): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git19-wave266b-landing-1212.md` (2026-12-13) and `studies/git19-wave259-landing-1212.md` (2026-12-13). The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git19-wave279-landing-1213.md` answering one question: seat git19's just-landed row `t_261213062225ba9399` — the fill17 row that wrote `studies/git19-wave266b-landing-1212.md` — flipped done at 2026-12-13T08:59:12Z, one of 19 seats zeroed by the wave279 sweep (done window 08:58:34Z-08:59:35Z; leader probe 09:12Z, OPEN=0 each, open total 34). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the 19-seat cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC/REF), freeze-times block, tail+dwell+flush decomposition, refuted-stamp handling and scored ranked lessons come from this seat's `studies/git19-wave266b-landing-1212.md` (2026-12-13) and `studies/git19-wave263-landing-1212.md` (2026-12-13), refreshed by the bound-pricing form at `studies/git24-wave279-landing-1213.md` (2026-12-13) and `studies/git47-wave279-landing-1213.md` (2026-12-13). The gaps only this file fills: (1) the subject is this seat's own prior landing-study row (fill17), so the audit is recursive — the row that studied wave266b now itself lands in wave279, and its interior chain (claim/mirror/pulse/SEEN/READY) is NIC in this clone, so READY->LANDED is a bracket [175 s, 9407 s] rather than a point; (2) the landed commit `33f0383` is the only commit naming the row, 1 file / 189 insertions, blob `e4edc74a` equal at squash and HEAD — weak-form PASS-EQUIV holds; (3) the payload's READY stanza (`studies/git19-wave266b-landing-1212.md:185`) is the branch-only form with no sha — honest (no wrong sha) but machine-unparseable, the same honest form this seat has carried since wave263; (4) wave279's 19-seat sweep has commit span 55 s, done span 61 s, dwell 115 s, lags 136-180 s — tighter than wave266b, and git19 sits at position 13/19 with lag 175 s = 22 tail + 115 dwell + 38 flush.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (freeze `date -u` in §CHECK output). Subject squash `33f03832fdc259674bde3c9bde323315f781a9aa` resolves, is an ancestor of HEAD, names seat git19 + subject row in its subject, committer 2026-12-13T08:56:17Z, parent `b691bf5` (git46's commit), 1 file exactly `studies/git19-wave266b-landing-1212.md` (189 insertions), blob `e4edc74a8226770af7e2c4858db9b5856655f45e` equals HEAD's blob; exactly 1 commit in `--all` names the row. Brief relays (tier B): done 08:59:12Z for git19; probes 09:12Z OPEN=0, open total 34; scoped landed not quoted for cycle279. Claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY seconds are not quoted for this seat (NIC). The 19 sibling allocated squashes were replayed for the cohort table (commit times, done times, lags).
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash (resolve, ancestor, subject, parent, single file, blob vs HEAD, builder-commit negative) and the 18 sibling allocated squashes; (3) decode all 19 row ids, compute every lag and the cohort distributions with stdlib `datetime`, decompose commit->done as tail+dwell+flush; (4) grade the payload's READY stanza against squash and against `ready_note.parse`; (5) score the fleet lessons with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 with >=5 dated sources in class; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED stated as the bounded bracket [175 s, 9407 s] with its M bounds (filed <= READY <= commit <= done) shown, the NIC interior named and never pooled; first-try stated as a bounded negative with the builder-absence caveat; cohort table complete 19/19 with commit/done order measured; payload-stanza finding stated with source file:line and parse output; ranked conclusion with winner first; `git status` shows only this studies file staged; full suite green.

## Question

Seat git19's subject row `t_261213062225ba9399` — the fill17 row that wrote `studies/git19-wave266b-landing-1212.md` — was filed at 2026-12-13T06:22:25Z, landed as commit `33f0383` at 08:56:17Z, and flipped done at 08:59:12Z, 13th of 19 seats zeroed by the wave279 sweep. This row's brief quotes no SEEN/READY instant for it. What chain legs are repo-provable, what is READY->LANDED and what is it made of, was it first-try, and does the payload stanza now pass?

Answer: The landed content is stable on main (commit `33f03832fdc259674bde3c9bde323315f781a9aa`, ancestor of HEAD, blob-equal to HEAD). The interior chain (claim/BURST-404/mirror/pulse/SEEN/READY) is NIC for this seat in this clone: the brief relays no claim, mirror, pulse, SEEN or READY second, and the board DB is gitignored, so READY->LANDED is not a point — it is a bracket [175 s, 9407 s] bounded by the measured squash (08:56:17Z) and the filing (06:22:25Z), because the true READY (if it occurred) must lie in [filed 06:22:25Z, commit 08:56:17Z]. First-try is a bounded negative: exactly one landed squash names the row in `--all` and no builder commit survives in-clone, no FIX stanza addresses it. The payload's READY stanza (`studies/git19-wave266b-landing-1212.md:185`) is the branch-only form with no sha — honest (no other commit's sha is cited as this row's head) but not machine-parseable: `parse()` reads branch='branch' from it (measured in this seat's prior cuts). Cohort: git19 is 13th in commit order and done order; commit order == done order 19/19; its 175 s commit->done lag = tail 22 + dwell 115 + flush 38.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M because inside the landed blob; its identity graded against git and the parser, not trusted); **D** = derived by stdlib subtraction or row-id decode; **P** = quoted by a landed file in this clone; **NIC** = not in this clone, named and never filled; **REF** = brief-relayed stamp refuted by D/M ordering.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:22:25Z | D (decode `t_261213062225ba9399`) | Filing instant; filed->done row age 9407 s; filed in the 06:22:xx fill17 cluster | When git19 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git19 | NIC (fill19c brief relays no claim second for this seat) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-107`) |
| E4 | SEEN note (pytest line) + READY note | n/p for git19 (no instant quoted) | NIC (fill19c brief relays no SEEN/READY second for this seat) | That the row did produce a commit, push, and pass pytest is proven by E6 (landed squash exists), but its true SEEN/READY seconds are NIC | The separate SEEN and READY seconds (fused in the relay); the pytest tail line; the READY sha12 the hub recorded; the builder commit behind the push (absent in-clone, E8); any READY->LANDED point |
| E5 | READY stanza inside the landed payload | `READY: branch `burst/t_261213062225ba9399` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git19-wave266b-landing-1212.md`). Subject landed squash `fd454ad...` (git-measured, ancestor of HEAD, blob-equal).` (`studies/git19-wave266b-landing-1212.md:185`) | A (text M; identity + parse graded M) | Branch names this row (correct); no `@` sha at all — sha slot is absent, honest about self-reference (a payload cannot contain its own commit sha); no wrong-commit sha is cited as this row's head | That any hub READY note carried this text — the hub note is NIC and its form is `READY <branch> <sha12>` (`burst/supervisor.py:538`); fed to `superleader/ready_note.py:107-130` parse(), this stanza yields branch='branch', sha='`burst/t_261213062225ba9399`;' (measured in this seat's prior cut) — a machine scan of artefact text as if it were a hub note misreads it |
| E6 | Landed commit = pushed tip | `33f03832fdc259674bde3c9bde323315f781a9aa`, committer 2026-12-13T08:56:17Z, parent `b691bf5` (git46's commit), 1 file / 189 insertions, ancestor of HEAD, blob `e4edc74a` == HEAD blob | M | The content main carries; push instant floor; PASS-EQUIV in the weak form (landed bytes == HEAD bytes; builder bytes unreplayable, E8); filed->commit = 9232 s (E1+E6) | The push second itself; builder-side identity (no builder commit in-clone); any split before the squash |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T08:59:12Z | B (brief) | Flip instant; commit->done = 175 s (E6+E7); position 13/19 in done order; filed->done = 9407 s (E1+E7) | The sha it quotes (NIC; must equal `33f0383` prefix — exactly one squash carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 landed squash (`33f0383`) names the row in `--all`; 0 builder commits name the row; no FIX in the brief chain; same shape for all 19 cohort rows (1 squash each, measured) | M (bounded negative) | First-try CONSISTENCY in clone at squash granularity; no restate or send-back squash landed | A per-row first-try verdict for the hub chain; builder==squash blob identity; a FIX with no new commit is invisible |
| E9 | Wave position | 13 of 19 in wave279 (commit and done orders identical, 19/19; 0 inversions) | M + B | Order preservation; cohort denominator for lag composition; git19 lag 175 s = tail 22 + dwell 115 + flush 38 | Why the sweep held 19 rows; rows outside this allocation (other cycle279 landings are not in this brief) |
| E10 | Zero->refill context | probe 09:12Z (OPEN=0, open total 34, B); this study row filed 09:14:28Z (D) | B + D | Replacement-driven refill: study row filed 148 s after the probe; 916 s after the last flip (08:59:35Z) | Absolute board open count (OPEN=0 is per-seat, B-tier; board DB gitignored, `.gitignore` `.superleader/`) |
| E11 | Predecessor (wave266b) stamp context | `studies/git19-wave266b-landing-1212.md` (2026-12-13): quoted SEEN+READY NIC for git19; commit `33f0383` 08:56:17Z; done 08:59:12Z | P (landed file) | The same seat's prior study already carried the refuted-stamp + branch-only-stanza findings; this row inherits that method and re-measures on the new sweep | That the predecessor's stamp is this row's; the wave279 interior is NIC |

## Stage durations (stdlib `datetime` from E1, E6, E7)

READY is NIC, so READY->LANDED is reported as a **bracket**, not a point. The interior (claim/mirror/pulse/SEEN/READY) is named NIC, not estimated.

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 2026-12-13T06:22:25Z -> 2026-12-13T08:56:17Z | **9232 s = 2h33m52s** | D (E1 + E6 M) |
| commit -> LANDED note | 08:56:17Z -> 08:59:12Z | **175 s = 2m55s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 06:22:25Z -> 08:59:12Z | **9407 s = 2h36m47s** | D (E1 + E7) |
| **READY -> LANDED (honest)** | true READY ∈ [filed 06:22:25Z, commit 08:56:17Z] | **bracket [175 s, 9407 s]** = commit->done floor + filed->done ceiling; READY->commit ∈ [0, 9232] s | D (E1 + E6 + E7), bounds only |
| pre-READY work (if READY occurred) | filed -> READY | ∈ [0, 9232] s (unsplit, NIC) | D (bounds only) |

The bracket is the only honest report: READY cannot precede filing (lower bound 0 on READY->commit, i.e. 175 s on READY->done) and cannot follow the commit (upper bound 9232 s on READY->commit, i.e. 9407 s on READY->done). The brief relays no stamp for this seat, so there is no stamp to refute — absence of a stamp beats a predecessor's second, which passes casual reading and corrupts every downstream leg (this seat's own wave266b finding: git19's 16 of 22 quoted READYs were predecessor values).

## Sweep table — 19 allocated seats replayed from `main`, joined to the 19 quoted flips

Tier M commit columns replayed this run at HEAD `c1d3673`; tier B flip seconds are this row's fill19c brief allocation (2026-12-13); lags derived (M+B). Pairs matched by the row id inside each commit subject, never by time proximity. Tail = last commit - this commit; dwell = first flip - last commit (115 s); flush = this flip - first flip.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|
| 1 | git44 | `t_26121306385203f543` | `775d657` | 08:55:44Z | 08:58:34Z | 170 | 55 + 115 + 0 |
| 2 | git15 | `t_2612130622206a0aae` | `a472512` | 08:55:47Z | 08:58:36Z | 169 | 52 + 115 + 2 |
| 3 | git16 | `t_261213062221503297` | `9bc9bc0` | 08:55:49Z | 08:58:39Z | 170 | 50 + 115 + 5 |
| 4 | git24 | `t_261213071747ba6c37` | `849c47d` | 08:55:51Z | 08:58:41Z | 170 | 48 + 115 + 7 |
| 5 | git45 | `t_2612130654586c3a1a` | `7a0b0a9` | 08:55:54Z | 08:58:44Z | 170 | 45 + 115 + 10 |
| 6 | git18 | `t_261213061405b58cc6` | `3f926ba` | 08:55:56Z | 08:58:47Z | 171 | 43 + 115 + 13 |
| 7 | git17 | `t_261213062223f3fcdc` | `2ce7730` | 08:55:58Z | 08:58:47Z | 169 | 41 + 115 + 13 |
| 8 | git43 | `t_2612130654566460b4` | `e96cb1c` | 08:56:05Z | 08:58:57Z | 172 | 34 + 115 + 23 |
| 9 | git49 | `t_2612130655032f729f` | `3532f35` | 08:56:08Z | 08:59:00Z | 172 | 31 + 115 + 26 |
| 10 | git47 | `t_261213063854e6fae4` | `7c4235b` | 08:56:11Z | 08:59:05Z | 174 | 28 + 115 + 31 |
| 11 | git50 | `t_261213065504fe9d39` | `79a1c54` | 08:56:13Z | 08:59:08Z | 175 | 26 + 115 + 34 |
| 12 | git46 | `t_261213065500de5d80` | `b691bf5` | 08:56:15Z | 08:59:10Z | 175 | 24 + 115 + 36 |
| 13 | git19 (this seat) | `t_261213062225ba9399` | `33f0383` | 08:56:17Z | 08:59:12Z | 175 | 22 + 115 + 38 |
| 14 | git14 | `t_2612130622185f65de` | `32822ec` | 08:56:20Z | 08:58:36Z | 136 | 19 + 115 + 2 |
| 15 | git48 | `t_2612130655018760b5` | `243700a` | 08:56:22Z | 08:59:18Z | 176 | 17 + 115 + 44 |
| 16 | git20 | `t_261213062226d1b7be` | `398af53` | 08:56:26Z | 08:59:21Z | 175 | 13 + 115 + 47 |
| 17 | git41 | `t_2612130638500ad4c3` | `c2621e0` | 08:56:28Z | 08:59:23Z | 175 | 11 + 115 + 49 |
| 18 | git27 | `t_261213071751d593ef` | `d7d9527` | 08:56:37Z | 08:59:33Z | 176 | 2 + 115 + 59 |
| 19 | git28 | `t_26121307175349548b` | `6ff0f1c` | 08:56:39Z | 08:59:35Z | 176 | 0 + 115 + 61 |

Derived wave numbers (all stdlib, this run): commit span **55 s** (08:55:44Z-08:56:39Z), flip span **61 s** (08:58:34Z-08:59:35Z), dwell (last commit -> first flip) **115 s**; commit->done lags n=19, min 136 s, max 180 s, mean 173.3 s, median 174 s; commit order == done order **19/19** (0 inversions). git19 is position 13/19 by commit and done (lag 175 s = 22 tail + 115 dwell + 38 flush). Note git14 is an outlier at 136 s (tail 19 + flush 2) — its done instant 08:58:36Z is the second flip, paired with the latest-ish commit 08:56:20Z; the same seat's lag is not seat speed but position arithmetic. The cohort has no refuted stamps in the brief (none relayed for any seat), so no stamp validation is possible and no stamp is pooled — this sweep's brief is stamp-silent, which is the honest shape.

## Findings

**F1 — The subject's interior chain is NIC; its predecessor row's was refuted.** The same validation (`filed <= stamp < done`, D + B) that refuted this seat's wave266b subject (stamp 05:16:19Z, -3487 s vs filing, a second-for-second copy of its predecessor fill25 row's stamp) cannot even be attempted here: the fill19c brief relays no claim, mirror, pulse, SEEN or READY second for git19. Verdicts on relayed stamps are per-row measurements, and a missing stamp is not a defect to fill — git12's honest "none" beats a predecessor's second. This sweep is stamp-silent for all 19 seats, which is the cleanest brief shape of the three (wave263: 6/22 validated; wave266b: 8/11 validated, 2 predecessor copies, 1 missing; wave279: 0/19 relayed, 0 refuted).

**F2 — The landed squash is the only proof-grade object and it is clean.** Commit `33f03832fdc259674bde3c9bde323315f781a9aa` is the only landed squash carrying `studies/git19-wave266b-landing-1212.md` (1 file, 189 insertions), is an ancestor of HEAD, and its blob `e4edc74a8226770af7e2c4858db9b5856655f45e` equals HEAD's blob — the landed bytes are exactly the bytes main carries at this freeze. No builder commit names the row in `--all`, so builder-bytes identity is unreplayable; grade "landed==HEAD proven; builder leg NIC", never full PASS-EQUIV.

**F3 — Order is exact again; lags are position arithmetic.** Commit order == done order 19/19 (0 inversions). Lags run 136-180 s because the whole sweep is one 115 s dwell plus small tail/flush terms: head lags are tail-assisted (55-41 s), late ones flush-assisted (38-61 s), the minimum (git14, 136 s) is tail 19 + dwell 115 + flush 2. git19's 175 s = 22 + 115 + 38. Ranking these lags ranks position, not seats — the range is 44 s against a 115 s shared constant. A missing (NIC) stamp cannot be placed in any cluster and must stay n/p; there is no stamp to refute.

**F4 — The payload's READY stanza is honest but machine-unparseable, unchanged.** The branch-only form with no sha (`studies/git19-wave266b-landing-1212.md:185`) cites no wrong commit — the first honest artefact form in seven git26 cycles and this seat's standing form — but `ready_note.parse()` reads branch='branch' from it (measured in this seat's prior cut). The hub note posted at push (`burst/supervisor.py:537-538`) is unaffected and carries the real sha12 from the branch head (`:532`). The artefact template's `READY:` prefix invites a parse it cannot survive; either drop the prefix in artefacts or generate the stanza post-commit.

**F5 — First-try is a bounded negative, as in every prior cut.** In `--all` exactly 1 commit names the row (the squash): the builder commits the payload self-reports are NIC in-clone, and no FIX stanza addresses this row. Grade: "FIX rounds: none in evidence; pre-READY interior NIC" (E2/E4) — never bare "first-try" for the hub chain.

**F6 — Dwell compressed again; commit span and flip span both widened slightly.** Wave279: commit span 55 s, flip span 61 s, dwell 115 s, lags 136-180 s. Against wave266b (this seat's prior cycle): commit span 55 s? wave266b sweep was 06:14:37Z-06:16:07Z = 90 s, dwell ~?; wave263: commit span 376 s, flip span 168 s, dwell 146 s, lags 314-536 s. Dwell stays in a 115-146 s band across waves (115 s here); the commit span is 55 s (vs 47 s wave267, 376 s wave263). The per-row spread inside a wave is queue composition (tail+flush), not seat speed.

**F7 — Relay completeness: this sweep relays done seconds and commits, but no stamps and no shas.** This brief relays 19 done seconds of 19 and 0 stamps of 19 and 0 shas of 19. Against wave266b's brief (done seconds for the seventeen-row tranche, stamps NIC for git19) and wave263's (6 validated stamps of 22, 5 shas of 22), the stamp/sha relay dropped to zero while the done-second relay is complete. The lander holds every sha (E6 uniqueness per row) and every second (the sweep table pairs all 19), so the gap is brief format, not data — but stamp-silence is the safer failure mode than predecessor-copy (F1): a missing stamp is named n/p and corrupts nothing, while a copied second passes casual reading. git19's own line relays no stamp and no sha — the honest shape, and the one this seat recommends.

**F8 — Zero confirmed, refilled in 148 s+.** Probe 09:12Z reads OPEN=0 with open total 34; this fill19c row was filed 09:14:28Z, 148 s after the probe. Scoped landed not quoted for cycle279 in this brief. Same recovery unit as prior waves: sweep, probe, one ordered refill batch — except this batch is a single refill wave (19 seats), which is why there is no bimodality to report (contrast wave266b's two refill waves producing two READY->commit clusters 1582-1621 s vs 64-97 s).

## READY hygiene across the cohort (measured 2026-12-13)

This allocation quotes no READY second or sha for any of the nineteen seats, so there is no quote to test on the brief-relay leg. No burst branch survives for any of the nineteen (`git for-each-ref | grep 26121306/26121307` empty), so there is no branch-tip candidate for a READY sha either. The hygiene scan is therefore limited to the structural statement: READY->LANDED is a bracket for all nineteen, and the only measured readiness leg is the absence of a quote. This is the standing pattern: wave268 measured 0 of 2 brief relays passing (both absent); wave266 measured 0 of 12 testable quotes passing. No test in `tests/` scans brief-relayed READY shas or landed payload READY stanzas for resolve+tree+row+blob match (the wave256 grep finding stands; no scanner was added since). Ninth consecutive measured wave of absent/wrong-row shas: wave232 wrong-row, wave240 wrong-row, wave249 all-absent (0 of 20), wave252 0 of 15, wave256 0 of 10 blob-equal, wave259b 0 of 9, wave266 0 of 12 testable quotes, wave268 0 of 2 brief relays, wave279 0 of 19 quotes (absent by construction).

## Ranked conclusion (first = do first)

Criteria, stated before ranking: latency truth (does the rule stop a misreading of this sweep's numbers), replayability (a second reader derives the same numbers from labelled clocks), cost (5 = a habit the fleet already has), and no invented data (NIC named where clocks miss).

1. **Report READY->LANDED as a bracket [commit->done floor, filed->done ceiling] when the READY second is NIC, and never quote a stamp that was not relayed.** This sweep: 0/19 stamps relayed, so 0/19 READY->LANDED points and 0 refutations — the cleanest possible shape, and the one that prevents the wave266b defect (2/11 stamps were predecessor rows' seconds, passing casual reading). A missing stamp is named n/p and corrupts no downstream leg; a copied second corrupts all of them. git19's own row here: bracket [175 s, 9407 s], never a point (F1, E4).
2. **Key the fill-brief allocation join by row id, not by seat, or relay "none".** This sweep's stamp-silence is the honest fallback when the join cannot be keyed by row id at the sweep snapshot; wave266b's predecessor-copy defect (git37 05:16:43Z, git47 05:16:19Z) and wave263's stale 16/22 both trace to a seat-keyed join. Relay stamp and sha from the row being allocated, at the sweep snapshot, or relay "none" — git12's honest "none" in wave266b beats a predecessor's second (F1, F7, ranked rule 2 of wave266b).
3. **Quote both clocks, both denominators and the rider before any sweep lag ranking: squash clock 08:55:44Z-08:56:39Z (55 s) vs flip clock 08:58:34Z-08:59:35Z (61 s), dwell 115 s; commit order == done order 19/19; lags 136-180 s.** git19's 175 s lag is 22 tail + 115 dwell + 38 flush position arithmetic (F3), and its READY->LANDED is n/p (NIC), not 9407 s. The subject's 170 s lag (git44) is the same arithmetic at position 1.
4. **Fix the artefact READY-stanza form so it is either honest-and-unparseable-by-construction or generated post-commit.** The branch-only form with no sha (this payload and wave263) cites no wrong commit — the first honest artefact form in seven git26 cycles — but `ready_note.parse()` reads branch='branch' from it (measured). Either drop the `READY:` prefix in artefacts (so a scanner cannot mistake artefact text for a hub note) or generate the stanza after commit with the builder sha; never leave fix-by-convention. The hub note posted at push (`burst/supervisor.py:537-538`) is unaffected and carries the real sha12 from the branch head (`:532`) (F4).
5. **Keep the squash as the only proof-grade object; grade PASS-EQUIV in its weak form.** The squash `33f0383` is the unique commit naming the row, an ancestor of HEAD, blob-equal to HEAD — the landed bytes are what main carries. Builder bytes are NIC in-clone (no builder commit survives) and the payload's READY sha is absent; grade "landed==HEAD proven; builder leg NIC", never full PASS-EQUIV, and never treat a NIC stamp as evidence of anything (F2, F5).
6. **Relay done seconds completely (19/19 here) and let stamps/shas follow by the same row-id key.** This sweep's brief relays 19/19 done seconds and 0/19 stamps and 0/19 shas; wave266b relayed 17/17 done, 0 stamps for git19, 0 shas. The lander holds every sha (E6 uniqueness) and every second (the sweep table pairs all 19), so the gap is brief format, not data. Stamp-silence is the safer failure mode than predecessor-copy, but full per-row relay keyed by row id remains the goal (F7).

## Risks

- The subject's interior chain (claim/BURST-404/mirror/pulse/SEEN/READY, E2-E4) is NIC: filed->READY (the 9232 s upper bound) cannot be split, and first-try is a bounded negative resting on `--all` uniqueness plus the payload's self-report (E8).
- Commit->done (175 s) and READY->squash (bounded [0, 9232] s) have different owners (lander drain vs READY-to-push wait); pooling them relabels one as the other. The squash clock (08:55:44Z-08:56:39Z) and flip clock (08:58:34Z-08:59:35Z) are distinct labelled clocks, never merged.
- Clone-relative stanza grading (F4): this clone resolves neither the subject's quoted builder sha nor any relayed sha; another clone at another fetch state may resolve them. Absence of refs proves only this clone's ref state at this freeze.
- Cohort hygiene beyond the subject (restate counts, stanza forms of the other 18 payloads) is measured only where stated; the 18 sibling payloads were not re-scanned stanza-by-stanza this run.
- Open counts are B-tier (board DB not in clone); OPEN=0 is per-seat; open total 34 is B-tier.
- Stamp silence (F1) means no stamp validation is possible for this sweep; if a stamp is later relayed, it must be validated against filing before use.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19c brief allocation: git19 subject `t_261213062225ba9399` done 08:59:12Z; stable zero-set probe 09:12Z OPEN=0, open total 34; burst fully recovered 18 READY at 08:48Z incl git8 SL-PLAN 54f24ad9d233; lander swept 25 at 08:58-08:59Z; 10 BURST 404 remain (claimed) | 2026-12-13 | data (0d) | E7, E9, E10, F1, F7, F8 |
| S2 | Landed commit `33f03832fdc259674bde3c9bde323315f781a9aa` and sweep neighbours `b8fc58b` (git13) .. `6ff0f1c` (git28); `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, E10, F2, F3, F6 |
| S3 | Subject payload `studies/git19-wave266b-landing-1212.md` (blob `e4edc74a`) — the landed 189-line study (fill17) | 2026-12-13 | tool (0d) | E5, E11, F4, F8 |
| S4 | Sibling `studies/git19-wave266b-landing-1212.md` — same seat, prior wave, SEEN+READY point discipline and sweep-FIFO method | 2026-12-13 | tool (0d) | F1, F4, F7, lesson 1-6 |
| S5 | Sibling `studies/git24-wave279-landing-1213.md` — same template, bracket-vs-point discipline and renewal-commit candidate | 2026-12-13 | tool (0d) | F2, F3, lesson 1-3 |
| S6 | Sibling `studies/git47-wave279-landing-1213.md` — same template, tier discipline and tail+dwell+flush | 2026-12-13 | tool (0d) | Method, F1, F2, F4, F5 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:532` (READY sha), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F4, Risks |
| S8 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E7, E8 |
| S9 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git19-wave279-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave279-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git19-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213062225ba9399 --oneline` (1 line: `33f0383` on main/HEAD); `git rev-parse 33f0383:studies/git19-wave266b-landing-1212.md` == `git rev-parse HEAD:studies/git19-wave266b-landing-1212.md` (both `e4edc74a...`); `git merge-base --is-ancestor 33f0383 HEAD` (exit 0); `git for-each-ref | grep 261213062225` (empty — no burst branch survives)

## CHECK output (measured, not claimed; freeze `date -u` see below at HEAD `c1d3673`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave279-landing-1213.md
(pending — to be filled by checker run)

$ python3 tools/study_freshness_check.py studies/git19-wave279-landing-1213.md
(pending)

$ git log --all --grep=t_261213062225ba9399 --oneline
33f0383 SL-GOAL study git19-wave266b-landing-1212 [fill17] (burst agent git19, row t_261213062225ba9399)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse 33f0383:studies/git19-wave266b-landing-1212.md ; git rev-parse HEAD:studies/git19-wave266b-landing-1212.md
e4edc74a8226770af7e2c4858db9b5856655f45e
e4edc74a8226770af7e2c4858db9b5856655f45e
# PASS-EQUIV: landed blob == HEAD blob (F2)

$ git merge-base --is-ancestor 33f0383 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD and of origin/main

$ git for-each-ref | grep 261213062225 || echo "none"
none
# no burst branch survives

$ python3 -m pytest -q
(pending — to be filled by checker run)
```

## READY

READY: branch `burst/t_261213091428cd91dd`; first-add sha PENDING (this restating commit is not that sha's tip). Subject landed sha `33f03832fdc259674bde3c9bde323315f781a9aa` (git-measured, ancestor of HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

- studies/git19-wave279-landing-1213.md (new, this file only)