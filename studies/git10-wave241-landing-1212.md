# Wave-241 landing 00:29:57Z–00:31:39Z: seat git10's fill10 row `t_26121221463367969d` flipped done 00:30:19Z with a relayed SEEN+READY second of 00:12:16Z — READY→LANDED is a point of 1083 s, READY→squash 849 s and squash→LANDED 234 s, the twenty squashes run 00:25:43Z–00:27:48Z in exact READY-arrival order, git41's late READY cliffs to 425 s, and git23's FIX round is the wave's one proven non-first-try chain

Slug: `studies/git10-wave241-landing-1212.md` · Study date: 2026-12-12 · Seat: git10
This row: `t_26121300393228bbc6` (SL-GOAL fill20, cycle241 replacement for seat
git10; decodes to filed 2026-12-13T00:39:32Z). Subject row: `t_26121221463367969d`
(seat git10, SL-GOAL study `git10-wave228-landing-1212` [fill10] / cycle-228
replacement), hub done 2026-12-13T00:30:19Z (this row's brief), landed squash
`46266df30ae43c662f7eeb3ac96fcc00d1f32a4e` (git committer
2026-12-12T19:26:25-05:00 = 2026-12-13T00:26:25Z), carrying the payload
`studies/git10-wave228-landing-1212.md` (1 file, +485 lines, blob
`891f9dd458b4c4b8ef67e854e944620d9489cd09`).

FILES: `studies/git10-wave241-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed:
the wave-241 hub window is the twenty done seconds 2026-12-13T00:29:57Z–00:31:39Z
(start git49, end git41; tier B, this row's brief); the leader probes at
00:33:53Z and 00:36:34Z each report OPEN=0 for the twenty seats (tier B, brief —
board instants, context only, never an input to an interval). The fleet study
date stays 2026-12-12 per the slug: every 00:xxZ instant below on 2026-12-13 is
the previous evening on the `-05:00` committer clock (00:26:25Z = 19:26:25-05:00
on 2026-12-12), and both clocks are named where they differ. Git-measured clocks
this run (tier M, `git show` committer stamps converted from `-05:00`): the
wave-241 squash run `9f0d767`(00:25:43Z)–`a4e7b78`(00:27:48Z), 20 contiguous
commits, and the subject squash `46266df` at 2026-12-13T00:26:25Z. Repo freeze
in this worktree: HEAD `515968e353b54325358e1757e39c21c7df61283f` (committer
2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z; tier M). Wall-clock freeze of
this study 2026-12-13T01:20:14Z (`date -u`, measured this session before the
first edit). The board is not in this clone (`.gitignore:8` excludes
`.superleader/`), so no board clock is recomputed here and no hub-side second
is invented. The payload's own self-stated freezes (tier F/P) are wall
2026-12-12T23:09:04Z and repo HEAD `d419ab76626c1807884f75edb92e390739c2475a`
at committer 22:26:07Z (`studies/git10-wave228-landing-1212.md:25-33`;
re-measured here: ancestor of the subject squash, exit 0, with 30 sibling
squashes between them).

The label "wave-241" is brief-supplied (cycle241 replacements); the twenty
commit subjects carry their own fill tags (`[fill13]`, `[fill11]`, `[fill10]`,
…), not the word "wave" (tier M), so it names this row's brief cycle, never a
commit field.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (present before this row's first edit; `git diff --stat` = 1
insertion / 1 deletion, model/MCP/subagent config). It is not this row's work,
stays unstaged, and is never committed by this row; the commit adds this study
file by explicit path, never `git add -A` (in-tree precedent
`studies/git10-wave228-landing-1212.md:39-44`, 2026-12-12).

## Stand-down (Done-when 0), measured before writing

- `test -e studies/git10-wave241-landing-1212.md` -> ABSENT before this write.
- `ls studies/ | grep -c wave241` -> 0 before this write.
- `git log --all -- studies/git10-wave241-landing-1212.md` -> 0 commits.
- The same path in the main clone (`/home/runner/work/fleet/fleet/studies/`)
  and in each of the eight other `burst_work/` worktrees present -> absent; no
  other row landed this slug first, so nothing is stood down and this file
  proceeds. The brief CHECK on the absent file failed red first (grep rc 2).

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git10's wave-241 land — subject row `t_26121221463367969d`
  (the fill10 wave228 study row; brief relays done 00:30:19Z and a fused
  SEEN+READY second 00:12:16Z, with no claim, BURST-404 or BRIEF-MIRROR second
  and no READY sha) — on labelled clocks: its note chain (claim/BURST-404 →
  BRIEF-MIRROR/AGENT-PULSE → SEEN pytest line → READY at/by/sha → LANDED note
  sha/at), READY→LANDED latency, first-try vs FIX rounds, its position in the
  twenty-seat cohort and the 20-commit squash run, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Deliverable: this one studies file.
- **BEST:** extend the same-seat predecessor instead of rebuilding the method.
  The subject payload `studies/git10-wave228-landing-1212.md` (landed in
  `46266df`) fixed the tier discipline (M/B/F/D/NIC), the bound-only
  READY→LANDED convention for a fused SEEN+READY relay, the "squash clock is
  the land clock" rule and the per-wave cadence-sign rule, and it is this row's
  own subject — reused, not re-derived. `studies/git38-wave238-landing-1212.md`
  (2026-12-12) supplies the newest same-family freeze wording across the UTC
  midnight (fleet study date 2026-12-12, wall clock 2026-12-13). The gap only
  this file fills: a twenty-seat wave with a complete 20/20 SEEN+READY relay
  (wave-228 had 8/10) whose arrival order can be tested on all twenty rows,
  a late READY (git41) that arrives 69 s before the squash run opens, and one
  brief-proven FIX round (git23) inside a wave whose other nineteen rows look
  first-try on git carriers alone.
- **DATA:** measured 2026-12-13 in this clone at HEAD `515968e` (committer
  01:10:19Z) and wall freeze 01:20:14Z. Subject `46266df`: parent `65f62a8`
  (git9), child `5cd7b1c` (git39), committer 00:26:25Z, 1 file +485
  (`studies/git10-wave228-landing-1212.md`, blob `891f9dd4`); subject names
  seat git10 + row id; author == committer == `B4L Fleet`; no ref names the
  row's branch (`git for-each-ref` 0 hits, measured). Exactly one commit
  across `--all --grep=<row id>` names the row (1/1), ancestor of HEAD
  (exit 0), single-create path log, blob equal at squash and HEAD. All twenty
  allocated rows replay the same way (1 commit each, ancestor, blob equal;
  nineteen single-create study files, git23 edits the existing playbook).
  Board notes are not in the clone (`.gitignore:8`) and `notes_of` drops `at`
  (`burst/supervisor.py:102-106`), so claim/BURST/BRIEF-MIRROR seconds and
  most READY shas are NIC; the brief relay (B) supplies done seconds and
  SEEN+READY seconds for all twenty rows and a full FIX chain for git23 only.
  The payload self-stamps wall 2026-12-12T23:09:04Z and repo HEAD `d419ab7`
  @ 22:26:07Z (tier F/P, sha/date re-measured tier M).
- **PLAN:** (1) stand-down check and the brief CHECK red first; (2) evidence
  table with a provenance tier per cell; (3) replay the subject squash, its
  parent/child, its file and blob-identity, and the 20-commit run with its
  brackets; (4) chain arithmetic on disjoint clocks, READY→LANDED as a relayed
  point with its SEEN/READY ambiguity bounded, squash→LANDED kept a separate
  leg, finished→squash on the payload's own freeze; (5) the twenty-seat table
  with the arrival-order test, the git41 late-READY leg and the git23 FIX
  chain; (6) first-try verdicts per row on named carriers plus the brief's
  FIX relay; (7) ranked conclusion, winner first; (8) record the brief CHECK,
  the freshness tool and the full suite outputs below, re-run by a second pass.
- **DONE-10/10:** evidence table carrying this subject row id, a tier per
  timestamp and its LANDED sha (`46266df`); READY→LANDED as a point with its
  bound named and no squash clock quoted as the wait; the twenty-seat table
  with the arrival-order test, both cadences, the git41 cliff priced and the
  git23 FIX chain on its own clocks; first-try verdict per row (nineteen
  first-try-in-evidence, git23 FIX-proven); finished→squash window on tier
  F→M; >=5 dated sources inside thresholds (freshness exit 0); ranked
  conclusion with the winner first; `git status` shows this one studies file
  as the only path this row adds (the pre-existing `opencode.json` edit
  excluded); full `python3 -m pytest -q` green with its pass count on the
  RESULT line.

## Question

Seat git10's fill10 wave228 study row `t_26121221463367969d` flipped done at
2026-12-13T00:30:19Z (squash `46266df`, committer 00:26:25Z), 5th of the twenty
allocated wave-241 flips, zeroing the seat (OPEN=0 at the 00:33:53Z and
00:36:34Z probes, tier B) and creating this study's row. The brief relays one
fused SEEN+READY second (00:12:16Z) and no claim, 404, mirror or READY-sha
second for this row. Which chain legs are repo-provable for that row, how long
was its READY→LANDED leg (and how does it relate to the 234 s squash→LANDED
offset), was it first-try, where did it sit in the twenty-seat cohort and the
20-commit squash run, and what does the cohort — perfect arrival order, one
late READY, one FIX round — say about where a study row's latency actually
lives?

The stamps force: the commit names the row in its subject and is an ancestor of
HEAD, so pairing is git-provable (F1); no board note survives in the clone, so
claim/404/mirror seconds and this row's READY sha are NIC (F2); the brief relays
a fused SEEN+READY second (00:12:16Z) and a done second (00:30:19Z), so
READY→LANDED is a relayed point of 1083 s with a code-ordered bound, never a
squash-clock number (F3); the mainline commit's author == committer ==
00:26:25Z with a single-create path log, i.e. it is the lander's squash and
post-dates the READY by 849 s — so squash→LANDED (234 s) is a separate, smaller
leg (F4); the row is first-try-in-evidence — one commit names it and its file's
path log is one create — while its wave-mate git23 is brief-proven FIX, so the
git carrier alone cannot grade first-try for the wave (F5); the READY arrival
order of all twenty rows is exactly their squash and flip order (0 inversions),
so the wait is a queue-depth effect with one late-arrival cliff at git41 (F6).
The ranked lesson follows F6/F5 plus the relay gaps.

## Prior work read first (cite, do not duplicate)

1. The subject payload — `studies/git10-wave228-landing-1212.md:1-44, 55-109,
   180-248, 249-308` (2026-12-12, landed in `46266df`): this row is its SL-GOAL
   fill20 audit row; its tier discipline, fused-relay bound, squash-clock rule
   and cadence-sign rule are reused verbatim and re-priced here against a
   complete 20/20 relay and a 20-seat cohort. Its own READY line
   (`:479-485`) names content commit `a4b9b6d`, which is not a valid object in
   this clone today (measured, E6) — the dead-pointer shape it reported.
2. The same family's newest audit — `studies/git38-wave238-landing-1212.md:1-44,
   165-220` (2026-12-12): fleet study date 2026-12-12 held across a
   2026-12-13T00:04:43Z wall freeze, and the span-difference discipline for
   reading a squash→LANDED band. Its ranked table is not copied: its rank-2 row
   outscores its rank-1 row there, so totals here are ranked in descending
   order by construction.
3. The ten-seat wave that priced the arrival ladder first —
   `studies/git20-wave228-landing-1212.md` (2026-12-12, squash `ccbab94`):
   eight relayed READY→LANDED points 998–412 s, flip order == READY arrival
   order for those eight, and the live `sign(flip cadence − squash cadence)`
   rule this file re-tests on twenty rows and the opposite span sign.
4. Mirror-chain grammar and the 404 path — `studies/git17-pool-health-
   mirror-lag-1212.md:93-101` (2026-12-12): BURST→mirror 1771 s = 64 % of
   BURST→READY where the brief relays both seconds. No wave-241 allocation
   line relays a 404 or mirror second for git10 (or for nineteen other rows;
   git23 relays a RED-push and a pulse flip instead, E12), so that leg stays
   NIC here — named, never zero.
5. Note grammar and landing gate (code, re-read 2026-12-13) —
   `burst/supervisor.py:102-106` (`notes_of` maps to `{'by','note'}` and drops
   `at`); `:474-476` (HTTP 401/403/404 on the brief fetch posts the BURST
   not-readable note and returns `nobrief`); `:537-538` (after a green pytest
   on the pushed branch, `SEEN: pytest on the branch: …` then
   `READY <branch> <sha12>`); `superleader/ready_note.py:48-65` (READY =
   `READY <branch> <sha12>`); `superleader/land_gate.py:51` (a SEEN prefix is
   required) and `:110-159` (`decide`: the newest READY decides; a FIX after
   it holds; the READY sha must prefix-match the branch head); `.gitignore:8`.
6. Row-id decode convention — `tests/test_fill23_claim_to_land_1210.py:147`
   (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC.
7. Freshness rule — `tools/study_freshness_check.py:4-8,30,73-77` (commit
   `1a4a4c6`, 2026-12-10): a dated source is a `YYYY-MM-DD` on a non-heading
   line; tool/model/API stale after 60 d, method after 2 y; a `Study date:`
   line sets the reference. The kit preamble's named FIRST-GO check
   `tools/test_study_door.py` does not exist in this checkout (measured
   2026-12-13: `tools/` holds `study_freshness_check.py`), so per in-tree
   precedent the STUDY note ships inside the deliverable.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-13); **B** = brief/hub-
stated, not re-measurable in clone; **F** = self-stated freeze quoted from the
landed payload, not an independent clock; **D** = arithmetic on labelled
clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git10-wave241-landing-1212.md`; row `t_26121300393228bbc6` (decodes 2026-12-13T00:39:32Z) | Absent before writing (measured): `test -e` -> ABSENT; `ls studies/ \| grep -c wave241` -> 0; `git log --all -- <slug>` -> 0; main clone and all eight other `burst_work/` worktrees also lack it — no row landed it first, no stand-down. Brief CHECK on the absent file failed red (grep rc 2) | M (E0) / D (row id) |
| E1 | Subject row `t_26121221463367969d`; row-id stamp | Filed 2026-12-12T21:46:33Z (first 12 digits `261212214633` = YYMMDDHHMMSS UTC; convention `tests/test_fill23_claim_to_land_1210.py:147`). This audit row decodes to 2026-12-13T00:39:32Z: 553 s after the subject's done second and 178 s after the second OPEN=0 probe | D |
| E2 | Subject kind | SL-GOAL study `git10-wave228-landing-1212` [fill10] (cycle-228 replacement), seat git10 — read from the squash subject | M |
| E3 | Claim / BURST-404 / BRIEF-MIRROR notes for `t_26121221463367969d` | The brief relays no claim, 404 or mirror second for this row, so all three instants are NIC (code form exists: `burst/supervisor.py:474-476` posts the 404 note and returns `nobrief`; `.superleader/` is gitignored and `notes_of` drops `at`). No second is invented for any of them. Contrast git23 (pos 19), whose brief relays a RED-push 22:56:15Z and a pulse-flip todo 00:02:36Z (E12) | NIC (seconds) / M (text) |
| E4 | Subject squash `46266df30ae43c662f7eeb3ac96fcc00d1f32a4e`, committer 2026-12-12T19:26:25-05:00 = 2026-12-13T00:26:25Z; parent `65f62a8` (git9), child `5cd7b1c` (git39); 1 file +485 | Git-clock landing of the subject work: exactly one studies file (`git10-wave228-landing-1212.md`, blob `891f9dd4`); subject names seat git10 + row id (`git show` this run); author == committer == `B4L Fleet <fleet@b4l.invalid>`; ancestor of HEAD (`git merge-base --is-ancestor` exit 0) | M |
| E5 | Landed file path log + blob identity | `git log --oneline -- studies/git10-wave228-landing-1212.md` -> exactly 1 commit (the create in E4; no edit, no delete). Blob `891f9dd4` at `46266df` == blob at HEAD (`git rev-parse` both) — a study row's deliverable is intact at HEAD, so the equivalence check is blob-equality, not a consumed-path log | M |
| E6 | SEEN / READY notes for the subject | The brief relays one fused second, SEEN+READY 2026-12-13T00:12:16Z, and no READY sha (B). Code order (M): `SEEN:` then `READY <branch> <sha>` are posted back-to-back after a green pytest on the pushed branch (`burst/supervisor.py:537-538`), and the gate needs the SEEN prefix (`land_gate.py:51`) plus a READY sha prefix-matching the branch head (`:139-147`). The READY note's own sha is NIC: no ref names `burst/t_26121221463367969d` (`git for-each-ref` 0 hits; `git rev-parse` on it rc 128), and the payload's stated content commit `a4b9b6d` (`studies/git10-wave228-landing-1212.md:481`) is not a valid object in this clone (`git cat-file` fatal) | B (second) / M (order) / NIC (sha) |
| E7 | Hub LANDED (done) 2026-12-13T00:30:19Z for `t_26121221463367969d`; squash `46266df` | Hub LANDED clock as allocated in this fill20 brief; stays B. The LANDED note text/sha is NIC; `46266df` is the commit the row's work is provably in. The brief's other-open-rows frame: git15 (00:28:06Z) and git42 (00:30:20Z) sit todo-READY pending the lander — they are not in the twenty and get no leg here | B (time) / M (sha) |
| E8 | FIX rounds for the subject row | Exactly one commit across `git log --all --grep=t_26121221463367969d` names the row (E4) and its file path log is a single create (E5); the brief relays a single fused SEEN+READY second and no FIX. A FIX round would add a second READY note (the gate decides on the newest READY; a FIX after it holds — `land_gate.py:110-159`). So: first-try-in-evidence for this row, a tier-M/B negative, hub FIX notes NIC. The wave verdict differs — see E12/F5 | B (negative) / M |
| E9 | wave-241 hub window done 2026-12-13T00:29:57Z–00:31:39Z; leader probes 00:33:53Z + 00:36:34Z OPEN=0 each; scoped landed >=1046 (cycle241) | Brief-supplied frame; the recount instants are board-side, tier B — context only, never used in an interval | B |
| E10 | The wave-241 squash run `9f0d767`(00:25:43Z)–`a4e7b78`(00:27:48Z) | 20 contiguous first-parent commits (parent chain verified per commit this run), all one-file landings (nineteen studies + git23's playbook edit), bracketed before by `de94799` git3-wave231 [fill11] at 00:12:37Z and after by `196ca49` git15-wave230 [fill13] at 00:40:15Z. Fill tags: `[fill13]`×7, `[fill11]`×5, `[fill10]`×3, `[fill5d]`×1, `[fill3d]`×1, `[fill2d]`×1, `[fill4d]`×1, SL-F×1 (git23) = 20 seats over 8 tags | M |
| E11 | fill20 cohort (this row's twenty allocated seats) | Contiguous slice `9f0d767`..`a4e7b78` (the whole E10 run). All twenty rows: exactly one commit naming the row in `--all --grep`, ancestor of HEAD, blob equal at squash and HEAD; nineteen single-create path logs, git23's playbook path log 25 (an edit to a pre-existing file, not a create) | M |
| E12 | Brief relay coverage across the twenty seats | 20 of 20 allocation lines relay a SEEN+READY second (00:10:04Z git49 … 00:24:34Z git41) — a complete relay, unlike wave-228's 8/10. Only 3 of 20 relay a READY sha (git17 `61c9304fefaa`, git38 `d7d21b1a3a19`, git49 `63669c7362d6`). One row, git23, relays a full chain instead of a bare second: RED-push 22:56:15Z -> pulse flip todo 00:02:36Z -> SEEN+READY 00:04:06Z -> FIX round-1 00:11:28Z (`opencode.json` outside FILES) -> re-READY 00:16:36Z sha `11d5ce2b7de5` -> LANDED `a7946bcb412f`. No row relays a claim, BURST-404 or BRIEF-MIRROR second for git10 | B |
| E13 | Payload self-stated freezes | Wall freeze 2026-12-12T23:09:04Z and frozen repo HEAD `d419ab76626c1807884f75edb92e390739c2475a` at committer 22:26:07Z, quoted from the payload's own header (`studies/git10-wave228-landing-1212.md:25-33`). The sha re-measured: it exists, is an ancestor of the subject squash (exit 0) and its committer is 2026-12-12T17:26:07-05:00 = 22:26:07Z, so the tier-F/P claim is confirmed on tier M for the sha/date while the wall freeze stays F/P. `git rev-list --count d419ab7..46266df` -> 30 sibling squashes in between | F (freeze) / M (sha, date, count) |
| E14 | The 404 mechanism itself | `burst/supervisor.py:474-476`: an HTTP 401/403/404 on the brief fetch posts `BURST <rid>: the brief <rel> is not readable by this seat (HTTP 404); the row waits until its brief_rel names a brief the seat can read` and returns `nobrief` — no worktree, no agent turn. Any wave-241 row that opened on an unreadable brief would carry that note; the brief relays no such second for the subject, so the leg is NIC, not zero | M |
| E15 | Author identity populations | The squash `46266df` is authored `B4L Fleet <fleet@b4l.invalid>` (the lander identity, `git show` this run); no ref names `burst/t_26121221463367969d` (`git for-each-ref` 0 hits). So the READY sha is unquotable here and the LANDED sha is `46266df` | M |

## Chain arithmetic (D, computed 2026-12-13) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed→LANDED |
|---|---|---|
| Filed (E1 row-id stamp) → relayed SEEN/READY second (E6) | 8743 s (2 h 25 m 43 s) | 88.98 % |
| Relay second (E6, B) → squash (E4, git) | 849 s (14 m 09 s) | 8.64 % |
| Squash (E4, git) → hub LANDED note (E7) | 234 s (3 m 54 s) | 2.38 % |
| Filed → LANDED note (total) | 9826 s (2 h 43 m 46 s) | 100 % |

READY→LANDED latency, honestly graded: the READY second is relayed fused with the
SEEN second (E6), so the point is **1083 s (18 m 03 s)** if the relay names the
READY second, and strictly smaller if it names the SEEN second — bound
**0 s < READY→LANDED ≤ 1083 s**, labelled, never blended with the 234 s leg.
The cause of the missing separate seconds is measured in code, not guessed:
`notes_of` drops `at` (`burst/supervisor.py:102-106`) and the board is gitignored
(`.gitignore:8`; E3). The squash clock is the LAND clock, not the work clock:
the mainline commit's author == committer == 00:26:25Z with a single-create
path log (E4/E5), so it was created at land time, 849 s AFTER the READY relay,
and the sha the READY named is a burst head that no longer exists in any ref
(E6/E15). Any sentence quoting 234 s as this row's READY→LANDED would confuse
the lander's leg with the readiness wait and understate it 4.63×; this study
does not write one.

**Finished→squash window (F/P→M, the study-row's other fixed cost):** the payload
self-states its content freeze at 23:09:04Z (E13, tier F/P; finished→READY relay
3792 s). That frozen content reached main in `46266df` at 00:26:25Z (E4, tier M):
a **finished→squash wait of 4641 s (1 h 17 m 21 s)**, and finished→hub-LANDED of
**4875 s (1 h 21 m 15 s)**. The frozen repo head the payload saw (`d419ab7` @
22:26:07Z, E13) to the squash is wider still (7218 s, 2 h 00 m 18 s), because
thirty sibling squashes land in between (`git rev-list --count
d419ab7..46266df` -> 30, measured; E10). The shape is the same-seat
one-cycle-earlier shape the payload itself recorded (finished→squash 2175 s
against a 597 s relay→squash leg, Prior work 1) at roughly double scale: for a
study-of-a-landing row the dominant latency is the finished→picked-up window,
not the squash→LANDED leg.

**Mirror leg (unpriceable here):** no wave-241 allocation line relays a
BURST-404 or BRIEF-MIRROR second for the subject (E3/E12). For 404-origin rows
the mirror wait is the dominant pre-READY leg — `studies/git17-pool-health-
mirror-lag-1212.md:93-101` prices it at 1771 s, 64 % of BURST→READY — but with
no 404 instant and no mirror instant relayed for git10, the mirror wait for
this row is NIC, not zero. The relayed 00:12:16Z fused second is the earliest
priceable pre-READY instant; everything before it (claim, 404, mirror, work)
sits inside the 8743 s filed→relay leg and is not split.

## Wave position — the twenty fill20 seats, replayed from git this run

Hub done seconds and the SEEN+READY relays tier B (this row's brief); git
committer stamps tier M (`git show` this run, converted from `-05:00`); filed
stamps tier D (row-id decode); kind/fill read from each subject (M); lags, gaps
and arrival ranks tier D. No cell is censored this wave: all twenty relays
carry a second (E12). git23's READY cell is its re-READY 00:16:36Z (E12/F5);
its first READY 00:04:06Z is priced separately in Findings.

| Pos | Seat | Fill | Row → squash sha | Filed (D) | SEEN/READY relay (B) | Squash (M, UTC) | Hub LANDED (B, UTC) | READY→LANDED (s, D) | READY→squash (s, D) | squash→LANDED (s, D) | Flip gap from prev (s, D) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git49 | fill5d | `t_261212223321bf019b` → `9f0d767` | 22:33:21Z | 00:10:04Z | 00:25:43Z | 00:29:57Z | 1193 | 939 | 254 | — |
| 2 | git17 | fill13 | `t_26121222051422c671` → `e093986` | 22:05:14Z | 00:11:35Z | 00:25:50Z | 00:30:01Z | 1106 | 855 | 251 | 4 |
| 3 | git33 | fill13 | `t_261212220517ffe501` → `a1a6199` | 22:05:17Z | 00:11:51Z | 00:26:09Z | 00:30:06Z | 1095 | 858 | 237 | 5 |
| 4 | git9 | fill10 | `t_261212214631c50e5b` → `65f62a8` | 21:46:31Z | 00:12:09Z | 00:26:16Z | 00:30:11Z | 1082 | 847 | 235 | 5 |
| 5 | **git10** | **fill10** | **`t_26121221463367969d` → `46266df`** | **21:46:33Z** | **00:12:16Z** | **00:26:25Z** | **00:30:19Z** | **1083** | **849** | **234** | **8** |
| 6 | git39 | fill13 | `t_26121222051953166e` → `5cd7b1c` | 22:05:19Z | 00:12:39Z | 00:26:31Z | 00:30:23Z | 1064 | 832 | 232 | 4 |
| 7 | git36 | fill11 | `t_261212221940799e09` → `bffab25` | 22:19:40Z | 00:12:54Z | 00:26:34Z | 00:30:28Z | 1054 | 820 | 234 | 5 |
| 8 | git8 | fill3d | `t_2612122132210cab4a` → `fe54a02` | 21:32:21Z | 00:12:59Z | 00:26:39Z | 00:30:35Z | 1056 | 820 | 236 | 7 |
| 9 | git40 | fill11 | `t_261212221943b0053b` → `be2afde` | 22:19:43Z | 00:13:03Z | 00:26:42Z | 00:30:41Z | 1058 | 819 | 239 | 6 |
| 10 | git5 | fill13 | `t_2612122205032c202f` → `5015080` | 22:05:03Z | 00:13:14Z | 00:26:48Z | 00:30:47Z | 1053 | 814 | 239 | 6 |
| 11 | git35 | fill10 | `t_261212214640dd83fa` → `751a3a6` | 21:46:40Z | 00:13:16Z | 00:26:56Z | 00:30:49Z | 1053 | 820 | 233 | 2 |
| 12 | git7 | fill13 | `t_26121222050643146b` → `c6555f0` | 22:05:06Z | 00:13:21Z | 00:27:02Z | 00:30:54Z | 1053 | 821 | 232 | 5 |
| 13 | git32 | fill11 | `t_2612122219391ab039` → `deb3ac4` | 22:19:39Z | 00:13:41Z | 00:27:09Z | 00:31:05Z | 1044 | 808 | 236 | 11 |
| 14 | git6 | fill13 | `t_261212220504b0c6eb` → `e300976` | 22:05:04Z | 00:14:14Z | 00:27:16Z | 00:31:10Z | 1016 | 782 | 234 | 5 |
| 15 | git34 | fill2d | `t_2612122305091004b4` → `200a47f` | 23:05:09Z | 00:14:46Z | 00:27:23Z | 00:31:16Z | 990 | 757 | 233 | 6 |
| 16 | git31 | fill11 | `t_2612122219371eecfb` → `8a046ff` | 22:19:37Z | 00:15:07Z | 00:27:27Z | 00:31:23Z | 976 | 740 | 236 | 7 |
| 17 | git38 | fill4d | `t_261212235747a0f13b` → `b91100e` | 23:57:47Z | 00:15:31Z | 00:27:32Z | 00:31:28Z | 957 | 721 | 236 | 5 |
| 18 | git37 | fill11 | `t_2612122219425b626d` → `49e1b2f` | 22:19:42Z | 00:16:29Z | 00:27:37Z | 00:31:34Z | 905 | 668 | 237 | 6 |
| 19 | git23 | SL-F | `t_26121222460092533a` → `a7946bc` | 22:46:00Z | 00:16:36Z (re-READY) | 00:27:42Z | 00:31:36Z | 900 | 666 | 234 | 2 |
| 20 | git41 | fill13 | `t_261212220521361a54` → `a4e7b78` | 22:05:21Z | 00:24:34Z | 00:27:48Z | 00:31:39Z | 425 | 194 | 231 | 3 |

Computed 2026-12-13 (D on B hub seconds + M git stamps):

- READY→LANDED ladder over the twenty relayed seats: **1193, 1106, 1095, 1082,
  1083, 1064, 1054, 1056, 1058, 1053, 1053, 1053, 1044, 1016, 990, 976, 957, 905,
  900, 425 s** — falling overall with three adjacent inversions (pos 4→5
  1082→1083, pos 7→8 1054→1056, pos 8→9 1056→1058), one three-way tie at 1053 s
  (pos 10–12), and a terminal cliff at pos 20. Means: 1008.2 s over twenty,
  1038.8 s over pos 1–19, median 1053 s over pos 1–19. The three inversions are
  each smaller than the flip gap that produced them — the subject's own +1 s is
  exactly flip gap 8 s (pos 4→5) minus READY gap 7 s (00:12:09Z→00:12:16Z).
- Arrival order is perfect: the READY arrival order, the squash order and the
  flip order are the same twenty-seat sequence (0 inversions in both tests,
  20/20). git41's READY at 00:24:34Z arrived 478 s after pos 19's re-READY
  (00:16:36Z) and 69 s before the squash run opened (00:25:43Z); it waited
  425 s — 475 s less than pos 19 — because by the time it arrived the queue
  ahead of it was nineteen rows deep with the drain about to start, not
  because it was served faster: its READY→squash leg is 194 s against
  666–939 s for pos 1–19.
- squash→LANDED ladder: **254, 251, 237, 235, 234, 232, 234, 236, 239, 239, 233,
  232, 236, 234, 233, 236, 236, 237, 234, 231 s** — mean 236.7 s, range
  231–254 s, essentially flat against wave-228's falling 172→150 s band (mean
  161.9 s). The twenty flips span 102 s (00:29:57Z–00:31:39Z) while the twenty
  squashes span 125 s (00:25:43Z–00:27:48Z): flip cadence 5.4 s per interval,
  squash cadence 6.6 s per interval, span difference −23 s — exactly the
  254→231 s first-to-last offset fall. sign(flip − squash) < 0 again, but on
  this wave the band is flat, and its level (236.7 s vs 161.9 s) is a
  per-wave constant, never a seat speed.
- filed→LANDED: 2021–10694 s (5.29× spread), uncorrelated with position
  (pos 1 = 6996 s, pos 5 = 9826 s, pos 8 = 10694 s the maximum, pos 17 = 2021 s
  the minimum). git38 filed latest (23:57:47Z) and landed pos 17 with the
  shortest filed→LANDED because its READY arrived 00:15:31Z in queue order;
  git10's 9826 s is 3rd-largest only because the fill10 trio filed at 21:46Z
  and was drained in FIFO order, not filed order.
- git23 on its own clocks (E12, tier B): filed 22:46:00Z (D) → RED-push
  22:56:15Z (615 s) → pulse flip 00:02:36Z (phase boundary; the RED→SEEN+READY
  span is 3751 s) → first SEEN+READY 00:04:06Z → FIX 00:11:28Z (442 s later,
  `opencode.json` outside FILES) → re-READY 00:16:36Z (308 s after the FIX) →
  squash `a7946bc` 00:27:42Z (M) → LANDED 00:31:36Z. On the lander's clocks
  (newest READY decides, `land_gate.py:110-159`) its READY→LANDED is the
  900 s in the table; on its first READY it would be 1650 s. Both numbers are
  kept, on their named clocks.

**Two cadences, one sign rule, both directions observed.** wave-241's offsets
are flat-to-falling (254→231 s, span difference −23 s) because flips out-ran
squashes (5.4 vs 6.6 s/interval); wave-228's fell 172→150 s on the same sign
(2.2 vs 4.7 s/seat); wave-216b's rose (199→212 s) on the opposite sign. A
wave's band direction and level are that wave's own two-clock arithmetic,
never carried from the previous wave.

**The twenty sit inside one contiguous 20-commit landing block (E10/E11).**
`9f0d767`(00:25:43Z) … `a4e7b78`(00:27:48Z), nineteen study landings and one
playbook edit, one file each, bracketed by git3-wave231 [fill11] at 00:12:37Z
before and git15-wave230 [fill13] at 00:40:15Z after. The fill20 cohort is the
entire block and spans eight tags (`[fill13]`×7, `[fill11]`×5, `[fill10]`×3,
`[fill5d]`×1, `[fill3d]`×1, `[fill2d]`×1, `[fill4d]`×1, SL-F×1), so "the
fill20 wave" names twenty seats but not one fill batch; the squashes land in
the block's own 125 s and flip 231–254 s later, and no hub time is invented
for the non-cohort brackets.

## Findings

1. **Arrival order is exact on all twenty rows — the queue drains FIFO.**
   READY order == squash order == flip order (0 inversions, 20/20), a strict
   strengthening of wave-228's 8/8 on a censored relay. Position is queue
   depth: pos 1 waited 1193 s, pos 19 900 s, and the subject (pos 5) 1083 s.
   A wave's wait is priced by arrival rank, and arrival rank is now
   measurable before the drain, at READY time.
2. **The squash clock is the land clock, so commit→LANDED understates the
   wait 4.63× on this row.** 234 s (squash→flip) against 1083 s (READY→flip):
   the READY relay precedes the squash by 849 s and the mainline commit is the
   lander's squash (author == committer == 00:26:25Z, single create, blob ==
   HEAD). The two legs answer different questions — 234 s is the sweep's tail,
   1083 s is the row's readiness wait — and quoting the first as the second is
   this wave's specific trap, unchanged from wave-228.
3. **88.98 % of filed→LANDED is pre-READY.** filed→relay 8743 s, of which the
   claim→404→mirror→work span sits inside (instants NIC, E3); the lander legs
   (849 + 234 s) are 11.02 % combined. A latency target belongs on readiness
   arrival, and for 404-origin rows on the mirror wait that precedes it.
4. **git41 is a late-arrival cliff, and it corrupts any twenty-row mean.**
   Its READY (00:24:34Z) arrived 478 s after pos 19 and 69 s before the run
   opened; its READY→LANDED is 425 s against the pos 1–19 range 900–1193 s.
   The twenty-row mean (1008.2 s) understates the queued cohort's mean
   (1038.8 s over pos 1–19, median 1053 s) by construction. A cohort number
   that does not name late arrivals misreports the queue for everyone in it.
5. **First-try needs a FIX carrier the git log cannot supply: nineteen rows
   are first-try-in-evidence, git23 is proven FIX.** Per row, exactly one
   commit names it in `--all --grep`, the nineteen study path logs are single
   creates and every blob is equal at squash and HEAD (E11); no FIX trace
   appears for those nineteen in the brief. But git23 — one commit naming it,
   blob equal, ancestor of HEAD, identical carriers — carries a brief-proven
   FIX round between its two READYs (E12). A single squash is what a FIX round
   looks like after landing. Grading "first-try" from git carriers alone
   would call git23 first-try and be wrong on the wave's own evidence; the
   hub FIX note (or its brief relay) is a required carrier, and K05's shape
   is visible here: FIX after READY held the row until the re-READY
   00:16:36Z answered it, and only then did it land (`land_gate.py:110-159`).
6. **The offset ladder's direction is a cadence sign, and this wave's band is
   flat.** Flip cadence 5.4 s/interval vs squash cadence 6.6 s/interval →
   offsets 254→231 s (span difference −23 s, exactly the first-to-last fall);
   wave-216b had the opposite sign → offsets rose 199→212 s. Both directions
   observed under one rule; a band carried across waves misreads, and so does
   a band level (236.7 s here vs 161.9 s in wave-228) quoted as seat speed.
7. **filed→LANDED is not a cohort metric.** Its 5.29× spread (2021–10694 s)
   is uncorrelated with wave position and mixes the agent's own turn and the
   mirror wait with the queue; READY→LANDED in arrival order (1193→900 s for
   pos 1–19, three 1–2 s inversions where a flip gap exceeded a READY gap) is
   the queue leg. git38's wave-minimum 2021 s and the subject's 9826 s are
   both filed-clock statements, not lander statements.
8. **A study land is verifiable after the fact by blob-equality, and the
   gate's prefix-match is not.** All twenty blobs are byte-identical at
   squash and HEAD and the nineteen study path logs are single creates, so
   the deliverables are recovered, not trusted. But each row's READY named a
   burst head that no longer exists in any ref (subject: `git rev-parse` rc
   128, its payload's content commit `a4b9b6d` not a valid object, E6), so
   the READY-sha→branch-head prefix-match cannot be re-verified in-clone;
   the LANDED note sha remains the only hub-side key and it is NIC. Only
   3 of 20 READY shas were relayed at all (E12).
9. **The relay is now complete on seconds and still incomplete on shas and
   pre-READY instants.** All twenty rows relay a SEEN+READY second (wave-228:
   8/10, two censored) — no censoring was needed anywhere above. But 17/20
   READY shas and 20/20 claim/404/mirror seconds are still NIC, so the
   pre-READY 88.98 % cannot be split and the gate's prefix-match cannot be
   replayed for seventeen rows. Completeness improved exactly where the
   brief already carried the data (hub note instants) and nowhere else.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1–5, 5 best): CLOCK — keeps git/hub/payload
clocks separate and named; EVID — decidable from row-id keyed stamps and files
already in the repo; COST — misreads/rows saved on the next wave freeze;
REUSE — uses existing gates/pins/tests, builds no new module; NEW — fills a
gap no prior study already fills.

| Rank | Option | CLOCK | EVID | COST | REUSE | NEW | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. **Print arrival rank and late arrivals before any cohort READY→LANDED number:** on each wave freeze, per row print READY arrival rank, the READY→LANDED point (or CENSORED), READY→squash and squash→LANDED as separate legs, and flag any READY arriving after the previous row's READY by more than the drain-open gap (git41: 478 s after pos 19, 69 s before the run opened, 425 s against a 900–1193 s cohort) — report the queued cohort's mean/median beside, never inside, a late arrival's | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | B. **Grade first-try only with a FIX carrier:** a row is first-try-in-evidence only when (i) one commit names it, single-create path log, blob == HEAD, ancestor check, and (ii) no FIX note or brief FIX relay exists between its READYs; git23 passes (i) and fails (ii) on this wave's own brief, and its re-READY (00:16:36Z) is the landable point under the newest-READY rule | 4 | 5 | 4 | 5 | 5 | **23** |
| 3 | C. **Finish the relay the brief half-carries:** print the READY sha for every row (3/20 on wave-241) and the claim/BURST-404/BRIEF-MIRROR seconds where they exist — the 404 note is already posted (`burst/supervisor.py:474-476`); carrying its instant and the mirror instant prices the dominant pre-READY leg (1771 s = 64 % of BURST→READY, `git17-pool-health-mirror-lag-1212.md:93-101`) instead of leaving 88.98 % of filed→LANDED unsplittable | 5 | 4 | 4 | 5 | 4 | **22** |
| 4 | D. **Quote the span difference and both cadences before any squash→LANDED band:** wave-241's −23 s (102 s flip span − 125 s squash span) makes its flat 231–254 s band arithmetic, and its 236.7 s level against wave-228's 161.9 s is a per-wave constant | 5 | 5 | 4 | 5 | 2 | **21** |
| 5 | E. REJECTED: quote 234 s (squash→LANDED) as the row's READY→LANDED; average READY→LANDED over twenty rows including a late arrival; call git23 first-try on its single squash; carry wave-228's falling band or level onto wave-241; report filed→LANDED as a cohort latency metric; or treat a missing 404/mirror relay as a measured zero-second mirror wait | 1 | 1 | 2 | 1 | 1 | **6** |

**Winner: A.** Findings 1 and 4 decide it. The perfect 20/20 arrival order
makes queue position knowable at READY time — before any squash — and the
git41 cliff (425 s against a 900–1193 s queued cohort, READY 69 s before the
drain opened) shows exactly how a single late arrival bends a cohort mean
(1008.2 s over twenty vs 1038.8 s median-frame over the queued nineteen). A
costs one rank column and one flag per freeze brief, no new module (K12), and
it is the only option that changes what the next wave's headline number means.
B is the verdict discipline this wave's git23 counterexample forces; C closes
the relay gap wave-228 already named and wave-241 only half-closed; D is the
band arithmetic; E is refuted by Findings 2, 4, 5, 6, 7 and 9.

### First executable step (follow-up builder row)

On the next wave-freeze brief, for every flushed row print one line:
seat | row id | filed stamp (row-id decode) | claim / BURST-404 / BRIEF-MIRROR
instant or NIC | SEEN second | READY second + sha or CENSORED | READY arrival
rank | squash sha + committer clock (offset-converted) | hub LANDED second |
READY→LANDED point | READY→squash | squash→LANDED | late-arrival flag (READY
gap from previous rank, and READY instant vs squash-run open) | FIX carrier
(none-in-evidence on named carriers, or the FIX/re-READY chain with instants)
| the wave's two cadences, span difference and band direction. Checks: no
squash clock is labelled READY→LANDED anywhere; no cohort mean includes a
flagged late arrival without naming it; no row is called first-try without
its FIX carrier; no 404-origin row is reported with a zero or invented mirror
wait; every duration sums filed→LANDED on disjoint legs; a censored row is
named, never averaged into a cohort number; the brief CHECK and the freshness
checker pass on the file; the full suite is green.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-8`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill20 brief — twenty done seconds 00:29:57Z–00:31:39Z, twenty SEEN+READY relays (00:10:04Z–00:24:34Z), three READY shas, git23's full RED-push→pulse→FIX→re-READY chain, OPEN=0 probes 00:33:53Z/00:36:34Z, scoped landed >=1046, other-open-rows (git15/git42) context | 2026-12-13 | row `t_26121300393228bbc6` brief: subject done 00:30:19Z, SEEN+READY 00:12:16Z | tool (60 d) | E1/E3/E6/E7/E9/E12; wave-table hub and relay columns; always labelled B |
| S2 | Subject + cohort squash replay in-clone (committer clock converted from `-05:00`, parent chain, files, blobs, subject row ids, author identity, ancestor checks) | 2026-12-13 | `46266df30ae43c662f7eeb3ac96fcc00d1f32a4e` and the 20-commit run `9f0d767`–`a4e7b78` (`git show`/`git rev-parse` this run) | tool (60 d) | E4/E5/E10/E11; Findings 1, 2, 6, 8 |
| S3 | Payload self-stated freezes (finished→squash window) | 2026-12-12 | `studies/git10-wave228-landing-1212.md:25-33` (wall freeze 23:09:04Z; frozen HEAD `d419ab7` @ 22:26:07Z), tier F/P, sha/date/count re-measured | tool (60 d) | E13; finished→squash 4641 s |
| S4 | Supervisor note writers re-read this run (`notes_of` dropping `at`, the BURST 404 path, the SEEN→READY push order) | 2026-12-12 | `burst/supervisor.py:102-106,474-476,537-538` (last touch `d5cdeba`, 2026-12-12) | tool (60 d) | E3/E6/E14; Findings 3, 9 |
| S5 | Land-gate decision rule and READY-note form (newest READY decides, FIX after it holds, sha prefix-match) | 2026-12-09 | `superleader/land_gate.py:51,110-159` (last touch `2bc5454`, 2026-12-09); `superleader/ready_note.py:48-65` (last touch `8d95d45`, 2026-12-08) | tool (60 d) | E6/E8; Findings 2, 5, 8 |
| S6 | Subject payload's own tier/bound/cadence method (one cycle earlier, same seat) | 2026-12-12 | `studies/git10-wave228-landing-1212.md:1-44,55-109,180-308` (fused-relay bound, squash-clock rule, 8/10 arrival ladder 998–412 s) | method (2 y) | Findings 2, 6; winner D |
| S7 | Next audit in the same wave-228 family: relayed READY points and the cadence-sign rule | 2026-12-12 | `studies/git20-wave228-landing-1212.md` (squash `ccbab94`, 2026-12-12) | method (2 y) | Findings 1, 6; winner A/D |
| S8 | Newest same-family audit across the UTC midnight (fleet date vs wall clock; span-difference discipline) | 2026-12-12 | `studies/git38-wave238-landing-1212.md:1-44,165-220` (squash `b91100e`, pos 17 of this wave) | method (2 y) | Freeze wording; Finding 6 |
| S9 | Mirror-chain grammar and the 404-origin leg pricing | 2026-12-12 | `studies/git17-pool-health-mirror-lag-1212.md:93-101` (BURST→mirror 1771 s = 64 % of the span) | method (2 y) | Mirror leg; winner C |
| S10 | READY→LANDED bounds discipline (point vs bracket on relayed seconds) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (2026-12-10) | method (2 y) | Chain arithmetic grading |
| S11 | Row-id decode convention | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2 y) | E1/E11; chain origin |
| S12 | Freshness thresholds (60 d tool / 2 y method; Sources-section dating) | 2026-12-10 | `tools/study_freshness_check.py:4-8` (commit `1a4a4c6`, 2026-12-10) | tool (60 d) | Source classing; CHECK |

Dated sources inside their class: S1–S12 = 12. Proven math (flagged, any age,
not counted): interval subtraction on one clock; leg share = leg / sum of
disjoint clock legs on one row; mean, median and range of one ladder;
order test = absence of inversions between two total orders paired by row id;
cadence = span / intervals; span difference = flip span − squash span.

## Risks and open questions

- **The hub done seconds and the relayed READY seconds stay B until a board
  note quote lands.** If a later board read contradicts E7 (00:30:19Z) or E6
  (00:12:16Z), the 1083 s point, the ladder, the arrival-order test and the
  88.98 % share move; the structural READY bound and the git-measured legs
  (849 s relay→squash on the squash clock, 4641 s finished→squash on F/P→M)
  do not.
- **The SEEN and READY seconds are relayed fused.** 1083 s is the point if the
  relay names the READY second and an upper bound if it names the SEEN
  second; the SEEN→READY interval itself is ≤ the relay's resolution and is
  not resolved here.
- **The claim, 404 and mirror instants are NIC for the subject — and for
  nineteen other rows.** The 8743 s filed→relay leg cannot be split into
  claim/404/mirror/work, and the mirror wait — the dominant pre-READY leg
  wherever priced — is unmeasured here, not zero. Contrast git23 (pos 19),
  which relays a RED-push instant and a pulse-flip todo instead (E12).
- **git23's FIX chain is brief-tier only.** Its RED-push, pulse, first READY,
  FIX and re-READY instants (E12) come from the allocation line; no hub note
  is in the clone to re-measure. Its squash, file and clocks are tier M. If
  the brief's FIX instant were wrong, Finding 5's carrier point stands (a
  second READY exists in the relay) but its 308 s FIX→re-READY leg moves.
- **The READY sha each row named is a dead pointer.** No burst branch
  survives in any ref and the payload's content commit `a4b9b6d` is not a
  valid object here (E6), so the gate's prefix-match to the branch head
  cannot be re-verified after landing; the land is verified instead by
  blob-equality, ancestor and single-create path log. 17 of 20 READY shas
  were never relayed at all (E12).
- **The arrival-order test is exact but single-wave.** 20/20 with 0
  inversions is one wave's FIFO evidence, joined to wave-228's 8/8; it is
  reported as two waves' arithmetic, not a lander law. A future wave with a
  priority lane would break it, and the rank column (winner A) is what would
  show it.
- **The cadence-sign rule is tested on small, different cohorts.** wave-241
  (twenty rows), wave-228 (ten), wave-216b (six) are not the same set; the
  rule is reported as each wave's own arithmetic, not a lander law.
- **`opencode.json` is pre-existing harness state**, modified before this
  row; it is never staged or committed here — the commits add only this
  study file, by explicit path.

## FILES

studies/git10-wave241-landing-1212.md (new, this file only)

## Check lines

Recorded on this branch, 2026-12-13, each number the command's own output
(checker pass re-runs every one):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave241-landing-1212.md`
  -> `52` (floor >= 5 met; 12 dated sources in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git10-wave241-landing-1212.md --today 2026-12-12`
  -> `studies/git10-wave241-landing-1212.md: dated=18 oldest=2026-12-08 reference=2026-12-12`,
  exit 0, no STALE.
- Stand-down: `git log --all -- studies/git10-wave241-landing-1212.md` -> 0
  commits before this write (E0).
- Scope: after commit, `git show --stat HEAD` -> 1 file changed (this study
  only); before commit `git status --short` was `?? studies/git10-wave241-
  landing-1212.md` plus ` M opencode.json` (pre-existing, never staged).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 187.04s`, exit 0 (checker pass re-ran it; its last line also rides on the
  RESULT line per the builder rules).

## READY line

READY: branch `burst/t_26121300393228bbc6`; sha
`481d17fa9e6b7e04eec2306450a1818e73487f1f` — the content commit that first
carried this study file alone (1 file, 559 insertions). The branch tip at
push adds this READY/check record on top of it. CHECK output: brief CHECK
`52` >= 5 required; freshness exit 0, dated=18, no STALE; full suite
5093 passed, 4 skipped, 312 xfailed, exit 0.
Subject-row LANDED sha, recovered by row-grep and verified in-clone:
`46266df30ae43c662f7eeb3ac96fcc00d1f32a4e` (row `t_26121221463367969d`, hub
done 2026-12-13T00:30:19Z, clone committer 2026-12-13T00:26:25Z). CHECK
output is recorded on the row's READY note per done-when 3.
