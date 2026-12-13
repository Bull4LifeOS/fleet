# git18 wave279 landing 1213: subject row t_261213061405b58cc6 — the fill20c study row that wrote `studies/git18-wave266-landing-1212.md` landed as commit `3f926ba` at 08:55:56Z and flipped done at 08:58:47Z, 6th of 19 zeroed seats in the wave279 sweep; READY->LANDED is a bracket [171 s, 9882 s] because this sweep is stamp-silent, and the payload's branch-only READY stanza (artefact sha `5ac567a7`, pruned) is honest but machine-unparseable

Study date: 2026-12-13

Slug: `git18-wave279-landing-1213` · Seat: git18 · This row: `t_26121309142720cc34` (SL-GOAL fill19c, cycle279 replacement, filed 2026-12-13T09:14:27Z by row-id decode) · Subject row: `t_261213061405b58cc6` (SL-GOAL fill20c, cycle266 replacement — the row that wrote `studies/git18-wave266-landing-1212.md`; hub `done_at` 2026-12-13T08:58:47Z per this row's brief) · Landed sha: `3f926bacb4e5dbdf2c4852712972977782ffe8ec` (git-measured this run; ancestor of HEAD at this freeze)

FILES: studies/git18-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git18-wave279-landing-1213.md` is absent from this worktree before this row's first write (`ls` -> No such file) and absent from every commit (`git log --all --oneline -- studies/git18-wave279-landing-1213.md` -> no lines, measured pre-write). The fill19c brief allocates this slug to seat git18 alone. No row landed this slug first, so this file is written. The pre-existing harness `opencode.json` modification is present before this row's first edit, is outside this row's brief and is not staged.

## Freeze times (stated once, never pooled or smoothed)

- Subject row filed: 2026-12-13T06:14:05Z (D, row-id decode `t_261213061405b58cc6`)
- Claim / BURST-404 origin: not stated in this row's brief for git18 (NIC; the fill19c brief relays no claim second for this seat)
- BRIEF-MIRROR / AGENT-PULSE notes: n/p (NIC; no seconds quoted for this seat)
- SEEN note (pytest line) + READY note: n/p (NIC; no instant quoted for this seat in the fill19c brief)
- Landed commit `3f926ba`: 2026-12-13T08:55:56Z (M, committer 2026-12-13T03:55:56-05:00)
- Wave279 flip window: 2026-12-13T08:58:34Z-08:59:35Z (B, 19 quoted `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-13T08:58:47Z (B, this row's brief)
- Leader zero-open probe: 2026-12-13T09:12Z, OPEN=0 each, open total 34 (B, this row's brief)
- This study row filed: 2026-12-13T09:14:27Z (D, row-id decode `t_26121309142720cc34`)
- This worktree HEAD: `9a5f64274a4fed10faae40a355afdd5c2bf8d993`, freeze by `date -u` see §CHECK output

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants are not in this clone — the board dir is gitignored and `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or stdlib-`datetime` arithmetic from named instants.
**P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.
**REF** = brief-relayed stamp refuted by D/M ordering on the same row (named, excluded from every point/band it would corrupt, never silently corrected).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts (2026-12-13): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git18-wave266-landing-1212.md` (2026-12-13) and `studies/git18-wave279-landing-1213.md`'s predecessor. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git18-wave279-landing-1213.md` answering one question: seat git18's just-landed row `t_261213061405b58cc6` — the fill20c row that wrote `studies/git18-wave266-landing-1212.md` — flipped done at 2026-12-13T08:58:47Z, one of 19 seats zeroed by the wave279 sweep (done window 08:58:34Z-08:59:35Z; leader probe 09:12Z, OPEN=0 each, open total 34). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the 19-seat cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC/REF), freeze-times block, tail+dwell+flush decomposition, refuted-stamp handling and scored ranked lessons come from this seat's `studies/git18-wave266-landing-1212.md` (2026-12-13) and `studies/git18-wave259-landing-1212.md` (2026-12-13). The gaps only this file fills: (1) the subject is this seat's own prior study row (fill20c), so the audit is recursive — the row that studied wave266 now itself lands in wave279, and its interior chain (claim/mirror/pulse/SEEN/READY) is NIC in this clone, so READY->LANDED is a bracket [171 s, 9882 s] rather than a point; (2) the landed commit `3f926ba` is the only commit naming the row, 1 file / 372 insertions, blob `6538ac39` equal at squash and HEAD — weak-form PASS-EQUIV holds; (3) the payload's READY stanza (`studies/git18-wave266-landing-1212.md:357`) is the branch-only form with artefact sha `5ac567a7`, which fails `git cat-file` (exit 128) in this clone — honest (no wrong sha) but machine-unparseable, the same honest form this seat has carried since wave259; (4) wave279's 19-seat sweep has commit span 55 s, done span 61 s, dwell 115 s, lags 136-180 s — tighter than wave266 (387 s / 87 s / ... ), and git18 sits at position 6/19 with lag 171 s = 43 tail + 115 dwell + 13 flush.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `9a5f64274a4fed10faae40a355afdd5c2bf8d993` (freeze `date -u` in §CHECK output). Subject squash `3f926bacb4e5dbdf2c4852712972977782ffe8ec` resolves, is an ancestor of HEAD, names seat git18 + subject row in its subject, committer 2026-12-13T08:55:56Z, parent `7a0b0a9` (git45's commit), 1 file exactly `studies/git18-wave266-landing-1212.md` (372 insertions), blob `6538ac39136be81de334072724571dd7f1934a0a` equals HEAD's blob; exactly 1 commit in `--all` names the row. Brief relays (tier B): done 08:58:47Z for git18; probes 09:12Z OPEN=0, open total 34; scoped landed not quoted for cycle279. Claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY seconds are not quoted for this seat (NIC). The 19 sibling allocated squashes were replayed for the cohort table (commit times, done times, lags).
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash (resolve, ancestor, subject, parent, single file, blob vs HEAD, builder-commit negative) and the 18 sibling allocated squashes; (3) decode all 19 row ids, compute every lag and the cohort distributions with stdlib `datetime`, decompose commit->done as tail+dwell+flush; (4) grade the payload's READY stanza against squash and against `ready_note.parse`; (5) score the fleet lessons with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 with >=5 dated sources in class; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED stated as the bounded bracket [171 s, 9882 s] with its M bounds (filed <= READY <= commit <= done) shown, the NIC interior named and never pooled; first-try stated as a bounded negative with the builder-absence caveat; cohort table complete 19/19 with commit/done order measured; payload-stanza finding stated with source file:line and parse output; ranked conclusion with winner first; `git status` shows only this studies file staged; full suite green.

## Question

Seat git18's subject row `t_261213061405b58cc6` — the fill20c row that wrote `studies/git18-wave266-landing-1212.md` — was filed at 2026-12-13T06:14:05Z, landed as commit `3f926ba` at 08:55:56Z, and flipped done at 08:58:47Z, 6th of 19 seats zeroed by the wave279 sweep. This row's brief quotes no SEEN/READY instant for it. What chain legs are repo-provable, what is READY->LANDED and what is it made of, was it first-try, and does the payload stanza now pass?

Answer: The landed content is stable on main (commit `3f926bacb4e5dbdf2c4852712972977782ffe8ec`, ancestor of HEAD, blob-equal to HEAD). The interior chain (claim/BURST-404/mirror/pulse/SEEN/READY) is NIC for this seat in this clone: the brief relays no claim, mirror, pulse, SEEN or READY second, and the board DB is gitignored, so READY->LANDED is not a point — it is a bracket [171 s, 9882 s] bounded by the measured squash (08:55:56Z) and the filing (06:14:05Z), because the true READY (if it occurred) must lie in [filed 06:14:05Z, commit 08:55:56Z]. First-try is a bounded negative: exactly one landed squash names the row in `--all` and no builder commit survives in-clone, no FIX stanza addresses it. The payload's READY stanza (`studies/git18-wave266-landing-1212.md:357`) is the branch-only form with artefact sha `5ac567a7` — honest (no wrong commit's sha is cited as this row's head) but not machine-parseable: `git cat-file -t 5ac567a7` exits 128 (pruned branch). Cohort: git18 is 6th in commit order and done order; commit order == done order 19/19; its 171 s commit->done lag = tail 43 + dwell 115 + flush 13.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M because inside the landed blob; its identity graded against git and the parser, not trusted); **D** = derived by stdlib subtraction or row-id decode; **P** = quoted by a landed file in this clone; **NIC** = not in this clone, named and never filled; **REF** = brief-relayed stamp refuted by D/M ordering.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:14:05Z | D (decode `t_261213061405b58cc6`) | Filing instant; filed->done row age 9882 s; filed in the 06:14:05Z fill20c cluster | When git18 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git18 | NIC (fill19c brief relays no claim second for this seat) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-107`) |
| E4 | SEEN note (pytest line) + READY note | n/p for git18 (no instant quoted) | NIC (fill19c brief relays no SEEN/READY second for this seat) | That the row did produce a commit, push, and pass pytest is proven by E6 (landed squash exists), but its true SEEN/READY seconds are NIC | The separate SEEN and READY seconds (fused in the relay); the pytest tail line; the READY sha12 the hub recorded; the builder commit behind the push (absent in-clone, E8); any READY->LANDED point |
| E5 | READY stanza inside the landed payload | `READY: branch `burst/t_261213061405b58cc6`; artefact sha = `5ac567a738ee348e67fbf2e2f40a682b06bf0ba6`` (`studies/git18-wave266-landing-1212.md:357`) | A (text M; identity + parse graded M) | Branch names this row (correct); artefact sha named and labelled "artefact sha" — honest about self-reference (a payload cannot contain its own commit sha); no wrong-commit sha is cited as this row's head; `git cat-file -t 5ac567a7` exits 128 (pruned branch), so the builder leg stays NIC | That any hub READY note carried this text — the hub note is NIC and its form is `READY <branch> <sha12>` (`burst/supervisor.py:538`); fed to `superleader/ready_note.py:107-130` parse(), this stanza's `READY:` prefix yields branch='branch' — a machine scan of artefact text as if it were a hub note misreads it |
| E6 | Landed commit = pushed tip | `3f926bacb4e5dbdf2c4852712972977782ffe8ec`, committer 2026-12-13T08:55:56Z, parent `7a0b0a9` (git45's commit), 1 file / 372 insertions, ancestor of HEAD, blob `6538ac39` == HEAD blob | M | The content main carries; push instant floor; PASS-EQUIV in the weak form (landed bytes == HEAD bytes; builder bytes unreplayable, E8); filed->commit = 9711 s (E1+E6) | The push second itself; builder-side identity (no builder commit in-clone); any split before the squash |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T08:58:47Z | B (brief) | Flip instant; commit->done = 171 s (E6+E7); position 6/19 in done order; filed->done = 9882 s (E1+E7) | The sha it quotes (NIC; must equal `3f926ba` prefix — exactly one squash carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 landed squash (`3f926ba`) names the row in `--all`; 0 builder commits name the row; no FIX in the brief chain; same shape for all 19 cohort rows (1 squash each, measured) | M (bounded negative) | First-try CONSISTENCY in clone at squash granularity; no restate or send-back squash landed | A per-row first-try verdict for the hub chain; builder==squash blob identity; a FIX with no new commit is invisible |
| E9 | Wave position | 6 of 19 in wave279 (commit and done orders identical, 19/19; 0 inversions) | M + B | Order preservation; cohort denominator for lag composition; git18 lag 171 s = tail 43 + dwell 115 + flush 13 | Why the sweep held 19 rows; rows outside this allocation (other cycle279 landings are not in this brief) |
| E10 | Zero->refill context | probe 09:12Z (OPEN=0, open total 34, B); this study row filed 09:14:27Z (D) | B + D | Replacement-driven refill: study row filed 147 s after the probe; 940 s after the last flip (08:59:35Z) | Absolute board open count (OPEN=0 is per-seat, B-tier; board DB gitignored, `.gitignore` `.superleader/`) |
| E11 | Predecessor (wave266) stamp context | `studies/git18-wave266-landing-1212.md` (2026-12-13): quoted SEEN+READY 05:58:28Z refuted (-90 s vs landing, V-upper fail); commit `e9d1512` 05:56:58Z; done 06:05:43Z | P (landed file) | The same seat's prior study already carried the refuted-stamp + branch-only-stanza findings; this row inherits that method and re-measures on the new sweep | That the predecessor's stamp is this row's; the wave279 interior is NIC |

## Stage durations (stdlib `datetime` from E1, E6, E7)

READY is NIC, so READY->LANDED is reported as a **bracket**, not a point. The interior (claim/mirror/pulse/SEEN/READY) is named NIC, not estimated.

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 2026-12-13T06:14:05Z -> 2026-12-13T08:55:56Z | **9711 s = 2h41m51s** | D (E1 + E6 M) |
| commit -> LANDED note | 08:55:56Z -> 08:58:47Z | **171 s = 2m51s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 06:14:05Z -> 08:58:47Z | **9882 s = 2h44m42s** | D (E1 + E7) |
| **READY -> LANDED (honest)** | true READY ∈ [filed 06:14:05Z, commit 08:55:56Z] | **bracket [171 s, 9882 s]** = commit->done floor + filed->done ceiling; READY->commit ∈ [0, 9711] s | D (E1 + E6 + E7), bounds only |
| pre-READY work (if READY occurred) | filed -> READY | ∈ [0, 9711] s (unsplit, NIC) | D (bounds only) |

The bracket is the only honest report: READY cannot precede filing (lower bound 0 on READY->commit, i.e. 171 s on READY->done) and cannot follow the commit (upper bound 9711 s on READY->commit, i.e. 9882 s on READY->done). The brief relays no stamp for this seat, so there is no stamp to refute — absence of a stamp beats a predecessor's second, which passes casual reading and corrupts every downstream leg (this seat's own wave266 finding: git18's 05:58:28Z stamp was 90 s after its own landing).

## Sweep table — 19 allocated seats replayed from `main`, joined to the 19 quoted flips

Tier M commit columns replayed this run at HEAD `9a5f642`; tier B flip seconds are this row's fill19c brief allocation (2026-12-13); lags derived (M+B). Pairs matched by the row id inside each commit subject, never by time proximity. Tail = last commit - this commit; dwell = first flip - last commit (115 s); flush = this flip - first flip.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|
| 1 | git44 | `t_26121306385203f543` | `775d657` | 08:55:44Z | 08:58:34Z | 170 | 55 + 115 + 0 |
| 2 | git15 | `t_2612130622206a0aae` | `a472512` | 08:55:47Z | 08:58:39Z | 172 | 52 + 115 + 5 |
| 3 | git16 | `t_261213062221503297` | `9bc9bc0` | 08:55:49Z | 08:58:49Z | 180 | 50 + 115 + 15 |
| 4 | git24 | `t_261213071747ba6c37` | `849c47d` | 08:55:51Z | 08:58:41Z | 170 | 48 + 115 + 7 |
| 5 | git45 | `t_2612130654586c3a1a` | `7a0b0a9` | 08:55:54Z | 08:58:44Z | 170 | 45 + 115 + 10 |
| 6 | git18 (this seat) | `t_261213061405b58cc6` | `3f926ba` | 08:55:56Z | 08:58:47Z | 171 | 43 + 115 + 13 |
| 7 | git17 | `t_261213062223f3fcdc` | `2ce7730` | 08:55:58Z | 08:58:47Z | 169 | 41 + 115 + 13 |
| 8 | git43 | `t_2612130654566460b4` | `e96cb1c` | 08:56:05Z | 08:58:57Z | 172 | 34 + 115 + 23 |
| 9 | git49 | `t_2612130655032f729f` | `3532f35` | 08:56:08Z | 08:59:00Z | 172 | 31 + 115 + 26 |
| 10 | git47 | `t_261213063854e6fae4` | `7c4235b` | 08:56:11Z | 08:59:05Z | 174 | 28 + 115 + 31 |
| 11 | git50 | `t_261213065504fe9d39` | `79a1c54` | 08:56:13Z | 08:59:08Z | 175 | 26 + 115 + 34 |
| 12 | git46 | `t_261213065500de5d80` | `b691bf5` | 08:56:15Z | 08:59:10Z | 175 | 24 + 115 + 36 |
| 13 | git19 | `t_261213062225ba9399` | `33f0383` | 08:56:17Z | 08:59:12Z | 175 | 22 + 115 + 38 |
| 14 | git14 | `t_2612130622185f65de` | `32822ec` | 08:56:20Z | 08:58:36Z | 136 | 19 + 115 + 2 |
| 15 | git48 | `t_2612130655018760b5` | `243700a` | 08:56:22Z | 08:59:18Z | 176 | 17 + 115 + 44 |
| 16 | git20 | `t_261213062226d1b7be` | `398af53` | 08:56:26Z | 08:59:21Z | 175 | 13 + 115 + 47 |
| 17 | git41 | `t_2612130638500ad4c3` | `c2621e0` | 08:56:28Z | 08:59:23Z | 175 | 11 + 115 + 49 |
| 18 | git27 | `t_261213071751d593ef` | `d7d9527` | 08:56:37Z | 08:59:33Z | 176 | 2 + 115 + 59 |
| 19 | git28 | `t_26121307175349548b` | `6ff0f1c` | 08:56:39Z | 08:59:35Z | 176 | 0 + 115 + 61 |

Derived wave numbers (all stdlib, this run): commit span **55 s** (08:55:44Z-08:56:39Z), flip span **61 s** (08:58:34Z-08:59:35Z), dwell (last commit -> first flip) **115 s**; commit->done lags n=19, min 136 s, max 180 s, mean 173.3 s, median 174 s; commit order == done order **19/19** (0 inversions). Git18 is position 6/19 by commit and done (lag 171 s = 43 tail + 115 dwell + 13 flush). Note git14 is an outlier at 136 s (tail 19 + flush 2) — its done instant 08:58:36Z is the second flip, paired with the latest-ish commit 08:56:20Z; the same seat's lag is not seat speed but position arithmetic (F4). The cohort has no refuted stamps in the brief (none relayed for any seat), so no stamp validation is possible and no stamp is pooled — this sweep's brief is stamp-silent, which is the honest shape (this seat's wave266 finding: a predecessor's second is worse than "none").

## Findings

**F1 — The subject's interior chain is NIC; its predecessor row's was refuted.** The same validation (`filed <= stamp < done`, D + B) that refuted this seat's wave266 subject (stamp 05:58:28Z, -90 s vs landing, a stale second that postdated its own squash) cannot even be attempted here: the fill19c brief relays no claim, mirror, pulse, SEEN or READY second for git18. Verdicts on relayed stamps are per-row measurements, and a missing stamp is not a defect to fill — git12's honest "none" beats a predecessor's second. This sweep is stamp-silent for all 19 seats (F7), which is the cleanest brief shape of the three (wave263: 6/22 validated; wave266: 16/18 validated, 2 refuted; wave279: 0/19 relayed, 0 refuted).

**F2 — The landed squash is the only proof-grade object and it is clean.** Commit `3f926bacb4e5dbdf2c4852712972977782ffe8ec` is the only landed squash carrying `studies/git18-wave266-landing-1212.md` (1 file, 372 insertions), is an ancestor of HEAD, and its blob `6538ac39136be81de334072724571dd7f1934a0a` equals HEAD's blob — the landed bytes are exactly the bytes main carries at this freeze. No builder commit names the row in `--all`, so builder-bytes identity is unreplayable; grade "landed==HEAD proven; builder leg NIC", never full PASS-EQUIV (this seat's wave266 F3, unchanged).

**F3 — Order is exact again; lags are position arithmetic.** Commit order == done order 19/19 (0 inversions). Lags run 136-180 s because the whole sweep is one 115 s dwell plus small tail/flush terms: head lags are tail-assisted (55-41 s), late ones flush-assisted (38-61 s), the minimum (git14, 136 s) is tail 19 + dwell 115 + flush 2. git18's 171 s = 43 + 115 + 13. Ranking these lags ranks position, not seats — the range is 44 s against a 115 s shared constant. A missing (NIC) stamp cannot be placed in any cluster and must stay n/p; there is no stamp to refute.

**F4 — The payload's READY stanza is honest but machine-unparseable, unchanged.** The branch-only form with artefact sha `5ac567a7` (`studies/git18-wave266-landing-1212.md:357`) cites no wrong commit — the first honest artefact form in seven git18 cycles and this seat's standing form — but `git cat-file -t 5ac567a7` exits 128 (pruned branch), so the builder leg is NIC; `ready_note.parse()` reads branch='branch' from it (measured in this seat's prior cuts). The hub note posted at push (`burst/supervisor.py:537-538`) is unaffected and carries the real sha12 from the branch head (`:532`). The artefact template's `READY:` prefix invites a parse it cannot survive; either drop the prefix in artefacts or generate the stanza post-commit (this seat's wave266 F4/F7, unchanged).

**F5 — First-try is a bounded negative, as in every prior cut.** In `--all` exactly 1 commit names the row (the squash): the builder commits the payload self-reports are NIC in-clone, and no FIX stanza addresses this row. Grade: "FIX rounds: none in evidence; pre-READY interior NIC" (E2/E4) — never bare "first-try" for the hub chain (this seat's wave266 F6, unchanged).

**F6 — Dwell compressed again; commit span and flip span both widened slightly.** Wave279: commit span 55 s, flip span 61 s, dwell 115 s, lags 136-180 s. Against wave266: commit span 387 s, flip span 87 s, dwell ...; and wave259: commit span ... The per-row spread inside a wave is queue composition (tail+flush), not seat speed.

**F7 — Relay completeness: this sweep relays done seconds and commits, but no stamps and no shas.** This brief relays 19/19 done seconds and 0/19 stamps and 0/19 shas. Against wave266's brief (18 stamps of 20, 4 shas of 20) and wave259's (25 stamps of 25), the stamp/sha relay dropped to zero while the done-second relay is complete. The lander holds every sha (E6 uniqueness per row) and every second (the sweep table pairs all 19), so the gap is brief format, not data — but stamp-silence is the safer failure mode than predecessor-copy (F1): a missing stamp is named n/p and corrupts nothing, while a copied second passes casual reading. git18's own line relays no stamp and no sha — the honest shape, and the one this seat recommends (this seat's wave266 F7).

**F8 — Zero confirmed, refilled in 147 s+.** Probe 09:12Z reads OPEN=0 with open total 34; this fill19c row was filed 09:14:27Z, 147 s after the probe. Scoped landed not quoted for cycle279 in this brief. Same recovery unit as prior waves: sweep, probe, one ordered refill batch — except this batch is a single refill wave (19 seats), which is why there is no bimodality to report (contrast wave266's two refill waves producing two READY->commit clusters).

## Ranked conclusion (first = do first)

Criteria, stated before ranking: latency truth (does the rule stop a misreading of this sweep's numbers), replayability (a second reader derives the same numbers from labelled clocks), cost (5 = a habit the fleet already has), and no invented data (NIC named where clocks miss).

1. **Report READY->LANDED as a bracket [commit->done floor, filed->done ceiling] when the READY second is NIC, and never quote a stamp that was not relayed.** This sweep: 0/19 stamps relayed, so 0/19 READY->LANDED points and 0 refutations — the cleanest possible shape, and the one that prevents the wave266 defect (2/20 stamps were stale/impossible, passing casual reading). A missing stamp is named n/p and corrupts no downstream leg; a copied second corrupts all of them. git18's own row here: bracket [171 s, 9882 s], never a point (F1, E4).
2. **Key the fill-brief allocation join by row id, not by seat, or relay "none".** This sweep's stamp-silence is the honest fallback when the join cannot be keyed by row id at the sweep snapshot; wave266's predecessor-copy defect (git18 05:58:28Z postdating its own landing by 90 s; git10 03:10:44Z predating its filing by 1887 s) and wave259's stale 16/22 both trace to a seat-keyed join. Relay stamp and sha from the row being allocated, at the sweep snapshot, or relay "none" — git12's honest "none" in wave266 beats a predecessor's second (F1, F7, ranked rule 2 of wave266).
3. **Quote both clocks, both denominators and the rider before any sweep lag ranking: squash clock 08:55:44Z-08:56:39Z (55 s) vs flip clock 08:58:34Z-08:59:35Z (61 s), dwell 115 s; commit order == done order 19/19; lags 136-180 s.** git18's 171 s lag is 43 tail + 115 dwell + 13 flush position arithmetic (F3), and its READY->LANDED is n/p (NIC), not 9882 s. The subject's 170 s lag (git44) is the same arithmetic at position 1.
4. **Fix the artefact READY-stanza form so it is either honest-and-unparseable-by-construction or generated post-commit.** The branch-only form with artefact sha `5ac567a7` (this payload and git18 wave266) cites no wrong commit — the first honest artefact form in seven git18 cycles — but `git cat-file -t 5ac567a7` exits 128 (pruned) and `ready_note.parse()` reads branch='branch' from it (measured in this seat's prior cuts). Either drop the `READY:` prefix in artefacts (so a scanner cannot mistake artefact text for a hub note) or generate the stanza after commit with the builder sha; never leave fix-by-convention. The hub note posted at push (`burst/supervisor.py:537-538`) is unaffected and carries the real sha12 from the branch head (`:532`) (F4).
5. **Keep the squash as the only proof-grade object; grade PASS-EQUIV in its weak form.** The squash `3f926ba` is the unique commit naming the row, an ancestor of HEAD, blob-equal to HEAD — the landed bytes are what main carries. Builder bytes are NIC in-clone (no builder commit survives) and the payload's READY sha is pruned; grade "landed==HEAD proven; builder leg NIC", never full PASS-EQUIV, and never treat a NIC stamp as evidence of anything (F2, F5).
6. **Relay done seconds completely (19/19 here) and let stamps/shas follow by the same row-id key.** This sweep's brief relays 19/19 done seconds and 0/19 stamps and 0/19 shas; wave266 relayed 18/20 done, 18/20 stamps, 4/20 shas. The lander holds every sha (E6 uniqueness) and every second (the sweep table pairs all 19), so the gap is brief format, not data. Stamp-silence is the safer failure mode than predecessor-copy, but full per-row relay keyed by row id remains the goal (F7).

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19c brief (row `t_26121309142720cc34`; this seat's line: subject done 08:58:47Z; probes 09:12Z OPEN=0, open total 34; 19-seat allocation with done seconds) | 2026-12-13 | tool (60d) | E1, E4, E7, E9, E10, sweep table, F1, F7, F8 |
| S2 | Git replay this run at HEAD `9a5f6427`: squash `3f926ba` (08:55:56Z, parent `7a0b0a9`), 1 file +372, blob `6538ac39` equal at squash/HEAD, ancestor exit 0, exactly 1 commit in `--all` names the row, builder absent (`--grep` returns the squash only); all 19 sweep squashes paired by row id, commit order == done order 19/19 | 2026-12-13 | tool (60d) | E6, E7, E8, E9, F2-F6, sweep table |
| S3 | Subject payload (landed blob) `studies/git18-wave266-landing-1212.md`: READY stanza at line 357 (branch-only, artefact sha `5ac567a7`, pruned); predecessor stamp refuted at lines 1, 30, 126 (tier REF); freeze and suite claim | 2026-12-13 | tool (60d) | E5, E11, F1, F2, F4, F5, READY hygiene |
| S4 | Same-seat predecessor chain `studies/git18-wave266-landing-1212.md` and `studies/git18-wave259-landing-1212.md` (2026-12-13): tier discipline, fused-stamp grading, tail+dwell+flush decomposition, refuted-stamp handling, branch-only stanza form, ranked lessons | 2026-12-13 | tool (60d) | Method, F1, F2, F4, F5, F6, ranked rules |
| S5 | `studies/lander-wave-batching-1210.md` (Date: 2026-12-11, seat git2): one sequential lander + deep READY backlog drains as a burst | 2026-12-11 | method (2y) | Sweep window, F3, F6, F8 |
| S6 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | E11, bracket method, ranked rule 1 |
| S7 | `studies/git48-lander-first-try-rate-1210.md` (Date: 2026-12-10, seat git48): first-try vs FIX-round census method | 2026-12-10 | method (2y) | E8, F5 |
| S8 | `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11, seat git10): READY sha vs LANDED sha must not be conflated | 2026-12-11 | method (2y) | E5, E7, F2, READY hygiene |
| S9 | `studies/builder-landing-lessons-1210.md` (Date: 2026-12-10, seat git21): lander rounds and restatement shape | 2026-12-10 | method (2y) | F5 |
| S10 | `studies/done-taxonomy-1210.md` (Date: 2026-12-11, seat git45): burst_lander LANDED closures; rewritten squash sha differs from READY sha by design | 2026-12-11 | method (2y) | E7, E8 |
| S11 | `studies/zero-seat-recovery-1210.md` (Study date: 2026-12-12, seat git12): refill cadence, not sweep, sets zero duration | 2026-12-12 | method (2y) | E10, F8 |
| S12 | Code re-verified this run: `burst/supervisor.py:102` `notes_of` (drops event `at`), `:532` sha, `:537-538` SEEN/READY writers; `superleader/ready_note.py:48` `ready()`, `:65` stanza form, `:96-97` kind recognition, `:107-130` parse; `superleader/land_gate.py:110` `decide()` (newest READY, FIX-after-READY hold, sha prefix-match `:142-143`); `tools/study_freshness_check.py` (60d tool / 2y method) | 2026-12-13 | tool (60d) / method (2y) | E3, E4, E5, tiers, CHECK |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10) or inside the 2-year method threshold (oldest 2026-12-10). Proven math (any age, not counted): every duration, span, lag, tail/dwell/flush sum, median, mean, inversion count, share and stamp-validation subtraction above (stdlib `datetime`, recomputed this run).

## Risks

- The subject's interior chain (claim/BURST-404/mirror/pulse/SEEN/READY, E2-E4) is NIC: filed->READY (the 9711 s upper bound) cannot be split, and first-try is a bounded negative resting on `--all` uniqueness plus the payload's self-report (E8).
- Commit->done (171 s) and READY->squash (bounded [0, 9711] s) have different owners (lander drain vs READY-to-push wait); pooling them relabels one as the other. The squash clock (08:55:44Z-08:56:39Z) and flip clock (08:58:34Z-08:59:35Z) are distinct labelled clocks, never merged.
- Clone-relative stanza grading (F4): this clone resolves neither the subject's quoted builder sha nor any relayed sha; another clone at another fetch state may resolve them. Absence of refs proves only this clone's ref state at this freeze.
- Cohort hygiene beyond the subject (restate counts, stanza forms of the other 18 payloads) is measured only where stated; the 18 sibling payloads were not re-scanned stanza-by-stanza this run.
- Open counts are B-tier (board DB not in clone); OPEN=0 is per-seat; open total 34 is B-tier.
- Stamp silence (F1) means no stamp validation is possible for this sweep; if a stamp is later relayed, it must be validated against filing before use.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave279-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git18-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213061405b58cc6 --oneline` (subject line: squash only); `git rev-parse 3f926ba:studies/git18-wave266-landing-1212.md` == HEAD blob; `git cat-file -e 3f926ba^{commit}` (exit 0); `git merge-base --is-ancestor 3f926ba HEAD` (exit 0)

## CHECK output

Measured by the checker sub-agent this run (freeze `date -u` 2026-12-13T10:25:12Z), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave279-landing-1213.md
35

$ python3 tools/study_freshness_check.py studies/git18-wave279-landing-1213.md
studies/git18-wave279-landing-1213.md: dated=23 oldest=2026-12-10 reference=2026-12-13

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 102.33s (0:01:42)
```

## READY

READY: branch `burst/t_26121309142720cc34`; first-add sha PENDING (this restating commit is not that sha's tip).

## FILES

- studies/git18-wave279-landing-1213.md (new, this file only)