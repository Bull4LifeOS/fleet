# Wave-228 landing 21:43:03Z–21:43:23Z: seat git20's fill6 row `t_261212193306434bd9` flipped done 21:43:12Z with a relayed SEEN+READY second of 21:30:29Z — so READY→LANDED is a point ladder of 998→412 s over the eight relayed seats that falls strictly with wave position (the flip order IS the READY arrival order), while the squash clock 21:40:28Z→21:43:12Z is only 164 s and must never be quoted as the wait: the mainline study commit is the lander's squash (author == committer == land instant, 1 file, single create), so it post-dates the READY by 599 s and understates the real wait 4.65×

Slug: `studies/git20-wave228-landing-1212.md` · Study date: 2026-12-12 · Seat: git20
This row: `t_261212214636b7175c` (SL-GOAL fill10, cycle-228 replacement for seat
git20; decodes to filed 2026-12-12T21:46:36Z, 2 m 34 s (154 s) after the leader
probe and 3 m 13 s (193 s) after the wave's last flip). Subject row: `t_261212193306434bd9`
(seat git20, SL-GOAL study `git20-wave216b-landing-1212` [fill6] / cycle-216b
replacement), hub done 2026-12-12T21:43:12Z (this row's brief), landed squash
`9528bd3cca7c98f3a67241a8ddbaa96efe351c87` (git committer 21:40:28Z), carrying
the payload `studies/git20-wave216b-landing-1212.md` (1 file, +379 lines, blob
`a5d94a059b3ece62da20c993d460e06e30ad3cd8`).

FILES: `studies/git20-wave228-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed:
the wave-228 hub window is the ten done seconds 2026-12-12T21:43:03Z–21:43:23Z
(first flip git42, last flip git45; tier B, this row's brief); the leader probe
at 21:44:02Z reports OPEN=0 for each of the ten seats (tier B, brief, board
instant — context only, never an input to an interval). Git-measured clocks this
run (tier M, `git show --date=iso-strict`, converted from the `-05:00` committer
offset — a `--date=format:'…Z'` rendering prints the local clock with a false `Z`
suffix, so every git second below is offset-converted): the wave-228 squash run
`c8da6f9`(21:40:11Z)–`c059b23`(21:40:53Z), 10 contiguous commits, and the subject
squash `9528bd3` at 2026-12-12T21:40:28Z. Repo freeze in this worktree: HEAD
`d419ab76626c1807884f75edb92e390739c2475a`, committer 2026-12-12T22:26:07Z,
equal to `origin/main` (0 ahead / 0 behind; tier M). Wall-clock freeze of this
study 2026-12-12T23:09:04Z UTC (`date -u`, measured this session). The board is
not in this clone (`.gitignore:8` excludes `.superleader/`), so no board clock is
recomputed here and no hub-side second is invented.

The label "wave-228" is brief-supplied (cycle-228 replacements); the ten commit
subjects carry the fill tags (`[fill4b]`…`[fill19]`), not the word "wave" (tier M),
so it names this row's brief cycle, never a commit field.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit; `git diff --stat` = model/MCP/
subagent config, 1 insertion / 1 deletion). It is not this row's work, stays
unstaged, and is never committed by this row; the commit adds this study file by
explicit path, never `git add -A` (in-tree precedent `studies/git20-wave216b-
landing-1212.md:30-35`, 2026-12-12).

## Stand-down (Done-when 0), measured before writing

- `test -e studies/git20-wave228-landing-1212.md` -> absent.
- `ls studies/ | grep -c wave228` -> 0.
- `git log --all -- studies/git20-wave228-landing-1212.md` -> 0 commits.
- `ls /home/runner/work/fleet/fleet/studies/git20-wave228-landing-1212.md` and the
  same path in each of the nine other `burst_work/` worktrees -> absent; no other
  row landed this slug first, so nothing is stood down and this file proceeds.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git20's wave-228 land — subject row `t_261212193306434bd9`
  (the fill6 wave216b study row; brief relays done 21:43:12Z and a fused
  SEEN+READY second 21:30:29Z with a "BURST-404 origin" and no 404 instant) — on
  labelled clocks: its note chain (claim/BURST-404 → BRIEF-MIRROR → SEEN pytest
  line → READY at/by/sha → LANDED note sha/at), READY→LANDED latency as far as
  evidence bounds it, first-try vs FIX rounds, its position in the ten-seat
  fill10 cohort and the 10-commit squash run, then >=5 dated sources and a ranked
  fleet lesson (first = do first). Deliverable: this one studies file only.
- **BEST:** extend the same-seat and same-family precedents instead of rebuilding
  the method. The subject payload `studies/git20-wave216b-landing-1212.md` fixed
  the tier discipline (M/B/F/D/NIC), the row-id pairing, the bound-only
  READY→LANDED convention and the "wave band direction is read per wave" rule, and
  it is this row's own subject — reused, not re-derived. The immediately-next audit
  in the same family, `studies/git18-wave230-landing-1212.md` (object `b378a12`,
  on branch `burst/t_261212220515a851ee`, not yet in main at this freeze), is the
  first study that could price READY→LANDED as points for five of fourteen rows
  and the first to price lag direction as `sign(flip cadence − squash cadence)`.
  The gap only this file fills: a ten-row wave in which eight of ten allocation
  lines relay a SEEN+READY instant, so READY→LANDED is a whole-cohort point ladder
  (998→412 s) rather than a band — and it falls strictly with wave position because
  the flip order is the READY arrival order — while the squash clock (150–172 s
  ladder) is a different leg that understates the wait 4.65× on this row.
- **DATA:** measured 2026-12-12 in this clone at HEAD `d419ab7` (committer
  22:26:07Z) and wall freeze 23:09:04Z. Subject `9528bd3`: parent `e467189`
  (git10), child `9d98c8b` (git35), committer 21:40:28Z, 1 file +379
  (`studies/git20-wave216b-landing-1212.md`, blob `a5d94a05`); subject names seat
  git20 + row id. Exactly one commit across `--all --grep=<row id>` names each of
  the ten wave-228 rows (10/10), each is an ancestor of HEAD, each path log is a
  single create and each blob is byte-identical at squash and HEAD. Board notes are
  not in the clone (`.gitignore:8`) and `notes_of` drops `at`
  (`burst/supervisor.py:102-106`), so claim/BURST-404/BRIEF-MIRROR seconds and the
  READY note's own sha are NIC for every row; the brief relay (B) supplies done
  seconds for all ten and SEEN+READY seconds for eight.
- **PLAN:** (1) stand-down check and the brief CHECK red first; (2) evidence table
  with a provenance tier per cell; (3) replay the subject squash, its parent/child,
  its file and blob-identity, and the 10-commit run with its brackets; (4) chain
  arithmetic on disjoint clocks, READY→LANDED as a relayed point with its SEEN/READY
  ambiguity bounded, squash→LANDED kept a separate leg; (5) the ten-seat fill10
  table with the arrival-order test; (6) first-try verdict on named carriers for all
  ten rows; (7) ranked conclusion, winner first; (8) record the brief CHECK, the
  freshness tool and the full suite outputs below, re-run by a second pass.
- **DONE-10/10:** evidence table carrying this subject row id, a tier per
  timestamp and its LANDED sha; READY→LANDED as a point ladder with its bound
  named and no squash clock quoted as the wait; the ten-seat table with the
  arrival-order test and the two cadences; first-try verdict per row on carriers;
  finished→squash window on tier F→M; >=5 dated sources inside thresholds
  (freshness exit 0); ranked conclusion with the winner first; `git status` shows
  this one studies file as the only path this row adds (the pre-existing
  `opencode.json` edit excluded); full `python3 -m pytest -q` green with its pass
  count on the RESULT line.

## Question

Seat git20's fill6 wave216b study row `t_261212193306434bd9` flipped done at
2026-12-12T21:43:12Z (squash `9528bd3`, committer 21:40:28Z), 5th of the ten
allocated wave-228 flips, zeroing the seat (OPEN=0 at the 21:44:02Z probe, tier B)
and creating this study's row. Which chain legs are repo-provable for that row, how
long was its READY→LANDED leg (and how does it relate to the 164 s squash→LANDED
offset), was it first-try, where did it sit in the ten-seat cohort and the 10-commit
squash run, and what does the cohort say about where a study row's latency actually
lives?

The stamps force: the commit names the row in its subject and is an ancestor of
HEAD, so pairing is git-provable (F1); no board note survives in the clone, so
claim/404/mirror seconds and the READY note's sha are NIC (F2); the brief relays a
fused SEEN+READY second (21:30:29Z) and a done second (21:43:12Z), so READY→LANDED
is a relayed point of 763 s with a code-ordered bound, never a squash-clock number
(F3); the mainline commit's author == committer == 21:40:28Z with a single-create
path log, i.e. it is the lander's squash and post-dates the READY by 599 s — so
squash→LANDED (164 s) is a separate, smaller leg (F4); the row is first-try-in-
evidence — one commit names it and its file's path log is one create (F5); the
eight relayed READY→LANDED points fall strictly with wave position and the flip
order is the READY arrival order, so the wait is a queue-depth effect (F6). The
ranked lesson follows F6/F4.

## Prior work read first (cite, do not duplicate)

1. The subject payload — `studies/git20-wave216b-landing-1212.md:1-22, 165-196`
   (2026-12-12): this row is its SL-GOAL fill10 audit row; its own findings (wave
   band direction must be read per wave; the study row's fixed cost is the
   finished→squash window, here 1071 s against a 206 s lander leg; READY→LANDED
   only as a code-ordered bound) are the one-cycle-earlier same-seat instances this
   file re-prices against a brief that now relays READY instants. Reused, not
   re-derived.
2. Next audit in the same family — `studies/git18-wave230-landing-1212.md:1-40`
   (object `b378a12`, branch `burst/t_261212220515a851ee`, 2026-12-12): the first
   study with point READY→LANDED values (five of fourteen rows, 707–1054 s) and the
   `sign(flip cadence − squash cadence)` pricing of ladder direction; its
   "READY sha is a dead pointer after landing" finding is re-measured here on a
   different row and a different branch.
3. Mirror-chain grammar and the 404 path — `studies/git7-mirror-recovery-landed-1212.md:11,47-49`
   (2026-12-12): claim/SEEN → BURST brief-404 → BRIEF-MIRROR → READY at/by/sha →
   LANDED note sha/at with its instants; `studies/git17-pool-health-mirror-lag-1212.md:93-101`
   (2026-12-12): the mirror wait as the dominant leg ("1771 s, 64% of the
   BURST→READY span").
4. Note grammar and landing gate (code, re-read 2026-12-12) —
   `burst/supervisor.py:472-476` (HTTP 401/403/404 on the brief fetch posts
   `BURST <rid>: the brief … is not readable by this seat (HTTP 404)…` and returns
   `nobrief`); `:530-538` (after a green pytest on the pushed branch, `SEEN: pytest
   on the branch: …` then `READY <branch> <sha>`); `superleader/ready_note.py:48-65`
   (READY = `READY <branch> <sha12>`); `superleader/land_gate.py:51` (a SEEN prefix
   is required) and `:110-159` (`decide`: the newest READY decides; a FIX after it
   holds; the READY sha must prefix-match the branch head); `burst/supervisor.py:102-106`
   (`notes_of` maps to `{'by','note'}` and drops `at`); `.gitignore:8`.
5. Row-id decode convention — `tests/test_fill23_claim_to_land_1210.py:147`
   (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC.
6. Freshness rule — `tools/study_freshness_check.py:4-8` (2026-12-12): a dated
   source is a `YYYY-MM-DD` on a non-heading line under a `## Sources` heading;
   tool/model/API stale after 60 d, method after 2 y; a `Study date:` line sets the
   reference and is not itself a source. The kit preamble's named FIRST-GO check
   `tools/test_study_door.py` does not exist in this checkout (`ls tools/` returns
   only `study_freshness_check.py`, measured 2026-12-12), so per in-tree precedent
   the STUDY note ships inside the deliverable.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-
stated 2026-12-12, not re-measurable in clone; **F** = self-stated freeze quoted
from the landed payload, not an independent clock; **D** = arithmetic on labelled
clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git20-wave228-landing-1212.md`; row `t_261212214636b7175c` (decodes 21:46:36Z) | Absent at HEAD `d419ab7` before writing (measured): `git log --all -- <slug>` -> 0; `ls studies/ \| grep -c wave228` -> 0; the main clone and all nine other `burst_work/` worktrees also lack it — no row landed it first, no stand-down | M (E0) / D (row id) |
| E1 | Subject row `t_261212193306434bd9`; row-id stamp | Filed 2026-12-12T19:33:06Z (first 12 digits `261212193306` = YYMMDDHHMMSS UTC; convention `tests/test_fill23_claim_to_land_1210.py:147`). This audit row decodes to 2026-12-12T21:46:36Z: 154 s after the probe, 3 m 13 s (193 s) after the last flip | D |
| E2 | Subject kind | SL-GOAL study `git20-wave216b-landing-1212` [fill6] (cycle-216b replacement), seat git20 — read from the squash subject | M |
| E3 | Claim / BURST-404 / BRIEF-MIRROR notes for `t_261212193306434bd9` | The brief relays "BURST-404 origin" with no second, so the 404 fetch instant, the mirror instant and the claim instant are NIC for this row (code form exists: `burst/supervisor.py:472-476` posts the 404 note and returns `nobrief`; `.superleader/` is gitignored and `notes_of` drops `at`). No second is invented for any of them | NIC (seconds) / M (text) |
| E4 | Subject squash `9528bd3cca7c98f3a67241a8ddbaa96efe351c87`, committer 2026-12-12T16:40:28-05:00 = 21:40:28Z; parent `e467189` (git10), child `9d98c8b` (git35); 1 file +379 | Git-clock landing of the subject work: exactly one studies file (`git20-wave216b-landing-1212.md`, blob `a5d94a05`); subject names seat git20 + row id (`git show` this run); ancestor of HEAD (`git merge-base --is-ancestor` exit 0) | M |
| E5 | Landed file path log + blob identity | `git log --oneline -- studies/git20-wave216b-landing-1212.md` -> exactly 1 commit (the create in E4; no edit, no delete). Blob `a5d94a05` at `9528bd3` == blob at HEAD (`git rev-parse` both) — a study row's deliverable is intact at HEAD, so the equivalence check is blob-equality, not a consumed-path log | M |
| E6 | SEEN / READY notes for the subject | The brief relays one fused second, SEEN+READY 21:30:29Z (B). Code order (M): `SEEN:` then `READY <branch> <sha>` are posted back-to-back after a green pytest on the pushed branch (`burst/supervisor.py:530-538`), and the gate needs the SEEN prefix (`land_gate.py:51`) plus a READY sha prefix-matching the branch head (`:139-147`). The READY note's own sha is NIC — `git rev-parse burst/t_261212193306434bd9` is fatal (the branch is gone from every ref after landing), so the prefix-match cannot be re-verified in-clone | B (second) / M (order) / NIC (sha) |
| E7 | Hub LANDED (done) 2026-12-12T21:43:12Z for `t_261212193306434bd9`; squash `9528bd3` | Hub LANDED clock as allocated in this fill10 brief; stays B. The LANDED note text/sha is NIC; `9528bd3` is the commit the row's work is provably in | B (time) / M (sha) |
| E8 | FIX rounds for the subject row | Exactly one commit across `git log --all --grep=t_261212193306434bd9` names the row (E4) and its file path log is a single create (E5); the brief relays a single fused SEEN+READY second and no FIX. A FIX round would add a second READY note (the gate decides on the newest READY; a FIX after it holds — `land_gate.py:110-159`). So: first-try-in-evidence, a tier-M/B negative, hub FIX notes NIC | B (negative) / M |
| E9 | wave-228 hub window done 2026-12-12T21:43:03Z–21:43:23Z; LEADER probe 21:44:02Z OPEN=0 each seat; scoped landed >=971 (cycle228) | Brief-supplied frame; the recount instant is board-side, tier B — context only, never used in an interval | B |
| E10 | The wave-228 squash run `c8da6f9`(21:40:11Z)–`c059b23`(21:40:53Z) | 10 contiguous first-parent commits, all SL-GOAL study rows, 1 file each (measured per commit). Brackets: before `a4d9b18` = git29-wave212 [fill7] at 21:25:16Z; after `d6db29e` = git18-wave216b [fill6] at 21:55:08Z (the wave-230 first landing). Fill tags: `[fill4b]`×1, `[fill7]`×2, `[fill2c]`×1, `[fill17]`×2, `[fill6]`×1, `[fill19]`×3 = 10 seats over 6 fills | M |
| E11 | fill10 cohort (this row's ten allocated seats) | Contiguous slice `c8da6f9`..`c059b23` (the whole E10 run). All ten rows: exactly one commit naming the row in `--all --grep`, ancestor of HEAD, single-create path log, blob equal at squash and HEAD | M |
| E12 | Brief relay coverage across the ten seats | 8 of 10 allocation lines relay a SEEN+READY second (git4 21:35:04Z, git9 21:33:54Z, git10 21:30:27Z, git20 21:30:29Z, git22 21:36:29Z, git27 21:27:11Z, git35 21:32:37Z, git42 21:26:25Z); git11 relays a BURST-404 instant (20:01:30Z) plus a pulse-flip todo (21:17:00Z) and no READY second; git45 relays only "todo at 21:38 census". Per-row censoring is therefore required; git11 and git45 are censored in every table below | B |
| E13 | Payload self-stated freezes | Wall freeze 2026-12-12T21:04:36Z and frozen repo HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1` at committer 20:40:25Z, quoted from the payload's own header (`studies/git20-wave216b-landing-1212.md:19-22`). The sha re-measured: it exists, is an ancestor of HEAD and its committer is 2026-12-12T15:40:25-05:00 = 20:40:25Z, so the tier-F claim is confirmed on tier M for the sha/date while the wall freeze stays F | F (freeze) / M (sha, date) |
| E14 | The 404 mechanism itself | `burst/supervisor.py:472-476`: an HTTP 401/403/404 on the brief fetch posts `BURST <rid>: the brief <rel> is not readable by this seat (HTTP 404); the row waits until its brief_rel names a brief the seat can read` and returns `nobrief` — no worktree, no agent turn. "BURST-404 origin" therefore means the row's chain opened on an unreadable brief | M |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed→LANDED |
|---|---|---|
| Filed (E1 row-id stamp) → relayed SEEN/READY second (E6) | 7043 s (1 h 57 m 23 s) | 90.23 % |
| Relay second (E6, B) → squash (E4, git) | 599 s (9 m 59 s) | 7.67 % |
| Squash (E4, git) → hub LANDED note (E7) | 164 s (2 m 44 s) | 2.10 % |
| Filed → LANDED note (total) | 7806 s (2 h 10 m 06 s) | 100 % |

READY→LANDED latency, honestly graded: the READY second is relayed fused with the
SEEN second (E6), so the point is **763 s (12 m 43 s)** if the relay names the READY
second, and strictly smaller if it names the SEEN second — bound
**0 s < READY→LANDED ≤ 763 s**, labelled, never blended with the 164 s leg. The
cause of the missing separate seconds is measured in code, not guessed: `notes_of`
drops `at` (`burst/supervisor.py:102-106`) and the board is gitignored
(`.gitignore:8`; E3). The squash clock is the LAND clock, not the work clock: the
mainline commit's author == committer == 21:40:28Z with a single-create path log
(E4/E5), so it was created at land time, 599 s AFTER the READY relay, and the sha
the READY named is a burst head that no longer exists in any ref (E6). Any sentence
quoting 164 s as this row's READY→LANDED would confuse the lander's leg with the
readiness wait and understate it 4.65×; this study does not write one.

**Finished→squash window (F→M, the study-row's other fixed cost):** the payload
self-states its content freeze at 21:04:36Z (E13, tier F). That frozen content
reached main in `9528bd3` at 21:40:28Z (E4, tier M): a **finished→squash wait of
2152 s (35 m 52 s)**, and finished→hub-LANDED of **2316 s (38 m 36 s)**. The frozen
repo head the payload saw (`6f0e39b2` @ 20:40:25Z, E13) to the squash is wider
still (3603 s, 60 m 03 s), because eight sibling squashes land in between
(`git rev-list --count 6f0e39b2..9528bd3` -> 8, measured; E10).
This is the same-seat, one-cycle-earlier shape the payload itself recorded
(19:07:37Z → squash 1071 s against a 206 s lander leg, Prior work 1): for a
study-of-a-landing row the dominant latency is the finished→picked-up window, not
the squash→LANDED leg.

## Wave position — the ten fill10 seats, replayed from git this run

Hub done seconds and the SEEN+READY relays tier B (this row's brief); git committer
stamps tier M (`git show --date=iso-strict` this run, converted from `-05:00`);
filed stamps tier D (row-id decode); kind/fill read from each subject (M); lags,
gaps and arrival ranks tier D. Censored cells are named, never filled by analogy.

| Pos | Seat | Fill | Row → squash sha | Filed (D) | SEEN/READY relay (B) | Squash (M, UTC) | Hub LANDED (B, UTC) | READY→LANDED (s, D) | READY→squash (s, D) | squash→LANDED (s, D) | Flip gap from prev (s, D) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git42 | fill4b | `t_261212195814884da2` → `c8da6f9` | 19:58:14Z | 21:26:25Z | 21:40:11Z | 21:43:03Z | 998 | 826 | 172 | — |
| 2 | git27 | fill7 | `t_261212184916172d24` → `afad9e0` | 18:49:16Z | 21:27:11Z | 21:40:17Z | 21:43:05Z | 954 | 786 | 168 | 2 |
| 3 | git11 | fill2c | `t_261212200051482611` → `0ab3f99` | 20:00:51Z | CENSORED (relay is a 404 instant 20:01:30Z + pulse-flip todo 21:17:00Z) | 21:40:20Z | 21:43:08Z | CENSORED | CENSORED | 168 | 3 |
| 4 | git10 | fill17 | `t_26121217220313aed9` → `e467189` | 17:22:03Z | 21:30:27Z | 21:40:24Z | 21:43:10Z | 763 | 597 | 166 | 2 |
| 5 | **git20** | **fill6** | **`t_261212193306434bd9` → `9528bd3`** | **19:33:06Z** | **21:30:29Z** | **21:40:28Z** | **21:43:12Z** | **763** | **599** | **164** | **2** |
| 6 | git35 | fill19 | `t_26121219302644f852` → `9d98c8b` | 19:30:26Z | 21:32:37Z | 21:40:33Z | 21:43:14Z | 637 | 476 | 161 | 2 |
| 7 | git9 | fill17 | `t_2612121722023dc510` → `59dccb4` | 17:22:02Z | 21:33:54Z | 21:40:38Z | 21:43:16Z | 562 | 404 | 158 | 2 |
| 8 | git4 | fill7 | `t_261212184911832c22` → `68ff1cb` | 18:49:11Z | 21:35:04Z | 21:40:42Z | 21:43:19Z | 495 | 338 | 157 | 3 |
| 9 | git22 | fill19 | `t_261212193010330133` → `c55022c` | 19:30:10Z | 21:36:29Z | 21:40:46Z | 21:43:21Z | 412 | 257 | 155 | 2 |
| 10 | git45 | fill19 | `t_261212193035bac286` → `c059b23` | 19:30:35Z | CENSORED (relay is only "todo at 21:38 census") | 21:40:53Z | 21:43:23Z | CENSORED | CENSORED | 150 | 2 |

Computed 2026-12-12 (D on B hub seconds + M git stamps):

- READY→LANDED ladder over the eight relayed seats: **998, 954, 763, 763, 637, 562,
  495, 412 s** — strictly non-increasing with wave position (8 of 8, 0 inversions),
  mean 698 s, range 412–998 s. The READY arrival order of those eight
  (git42, git27, git10, git20, git35, git9, git4, git22) is exactly their order in
  the wave, with the two censored seats (git11, git45) interleaved at positions 3
  and 10.
- squash→LANDED ladder: **172, 168, 168, 166, 164, 161, 158, 157, 155, 150 s** —
  non-increasing 10 of 10, mean 161.9 s. The ten flips span 20 s
  (21:43:03Z–21:43:23Z) while the ten squashes span 42 s (21:40:11Z–21:40:53Z):
  flip cadence 2.2 s per seat, squash cadence 4.7 s per seat, so
  sign(flip − squash) < 0 and the offset FALLS with position.
- filed→LANDED: 6137–15674 s (2.55× spread), uncorrelated with position (position 1
  = 6289 s, position 5 = 7806 s, position 10 = 7968 s, position 4 = 15667 s).
- The brief's own tag corroborates the ladder reading: git42 is marked "longest
  READY wait in wave" and is both position 1 and the maximum relayed point
  (998 s) — measured, not asserted by the brief alone.

**Two cadences, one sign rule, three waves, both directions.** wave-228's offset
FALLS (172→150 s) because flips out-ran squashes (2.2 vs 4.7 s/seat); wave-216b's
six offsets ROSE (199→212 s) because its flips lagged its squashes (4.8 vs 1.8
s/seat, Prior work 1); wave-204b's five fell (200→173 s). A wave's band direction is
therefore `sign(flip cadence − squash cadence)` computed from that wave's own two
clocks, never carried from the previous wave — the wave-230 pricing of that rule
(Prior work 2) re-verified here on a ten-row, opposite-sign sample.

**The ten sit inside one contiguous 10-commit study-landing block (E10/E11).**
`c8da6f9`(21:40:11Z) … `c059b23`(21:40:53Z), all SL-GOAL study rows, one file each,
bracketed by git29-wave212 [fill7] at 21:25:16Z before and git18-wave216b [fill6] at
21:55:08Z after (the wave-230 first landing). The fill10 cohort is the entire block
and spans six fills (`[fill4b]`×1, `[fill7]`×2, `[fill2c]`×1, `[fill17]`×2,
`[fill6]`×1, `[fill19]`×3), so "the fill10 wave" names ten seats but not one fill
batch; the squashes land in the block's own 42 s and flip 150–172 s later, and no
hub time is invented for the non-cohort brackets.

## Findings

1. **READY→LANDED is a point ladder in this brief, and it falls strictly with wave
   position.** Eight relayed points 998→412 s (0 inversions), and the flip order is
   the READY arrival order for those eight. The lander drained the queue in arrival
   order, so position ≈ queue depth: the first READY waited 998 s, the last 412 s,
   and the brief's "longest READY wait" tag on git42 (position 1, 998 s) matches
   the arithmetic. A wave's wait is priced by arrival order, not by filed order.
2. **The squash clock is the land clock, so commit→LANDED understates the wait
   4.65× on this row.** 164 s (squash→flip) against 763 s (READY→flip): the READY
   relay precedes the squash by 599 s and the mainline commit is the lander's
   squash (author == committer == 21:40:28Z, single create, blob == HEAD). The two
   legs answer different questions — 164 s is the sweep's tail, 763 s is the row's
   readiness wait — and quoting the first as the second is this wave's specific
   trap.
3. **90.23 % of filed→LANDED is pre-READY.** filed→relay 7043 s, of which the
   claim→404→mirror→work span sits inside for the three rows whose chain is
   "BURST-404 origin" (git9, git10, git20 — instants NIC, E3); the lander legs
   (599 + 164 s) are 9.77 % combined. A latency target belongs on readiness
   arrival, and for 404-origin rows on the mirror wait that precedes it.
4. **The whole wave is first-try-in-evidence: 10 of 10.** Per row, exactly one
   commit names it in `--all --grep`, the path log is a single create and the blob
   is equal at squash and HEAD; no FIX trace in the brief or clone, and the relay
   of one fused SEEN+READY second per row is consistent with one READY note (a FIX
   round would add a second — `land_gate.py:110-159`). The verdict is a bounded
   negative on named carriers, not a per-row PASS: hub FIX notes are NIC.
5. **The offset ladder's direction is a cadence sign, and this wave has the
   opposite sign to wave-216b.** Flip cadence 2.2 s/seat vs squash cadence 4.7
   s/seat → offsets fell 172→150 s; wave-216b had 4.8 vs 1.8 s/seat → offsets rose
   199→212 s. Both directions observed under one rule; a band carried across waves
   misreads.
6. **filed→LANDED is not a cohort metric.** Its 2.55× spread (6137–15674 s) is
   uncorrelated with wave position and mixes the agent's own turn and the mirror
   wait with the queue; READY→LANDED (412–998 s, ladder-ordered) is the queue leg.
7. **A study land is verifiable after the fact by blob-equality, and the gate's
   prefix-match is not.** All ten blobs are byte-identical at squash and HEAD and
   every path log is a single create, so the deliverable is recovered, not trusted.
   But each row's READY named a burst head that no longer exists in any ref
   (`git rev-parse burst/t_261212193306434bd9` fatal), so the READY-sha→branch-head
   prefix-match cannot be re-verified in-clone; the LANDED note sha remains the
   only hub-side key and it is NIC.
8. **The relay is uneven, so per-row censoring is mandatory.** Eight of ten seats
   relay a SEEN+READY second, one relays a 404 instant plus a pulse-flip todo, one
   relays only a census todo. git11 and git45 are censored in every table here; no
   leg of theirs is filled by analogy with a sibling's relayed second, and no
   cohort mean is computed over the eight and then attributed to the ten.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1–5, 5 best): CLOCK — keeps git/hub/payload
clocks separate and named; EVID — decidable from row-id keyed stamps and files
already in the repo; COST — misreads/rows saved on the next wave freeze; REUSE —
uses existing gates/pins/tests, builds no new module; NEW — fills a gap no prior
study already fills.

| Rank | Option | CLOCK | EVID | COST | REUSE | NEW | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. **Price READY→LANDED as the queue leg from the relayed SEEN/READY seconds, read the ladder in arrival order, and never quote the squash clock as the wait:** on each wave freeze print per row the relayed second (or CENSORED), the READY→LANDED point, the READY→squash and squash→LANDED legs separately, and the arrival-order rank; the ladder's direction comes from `sign(flip cadence − squash cadence)` on that wave's own two clocks (winner) | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | B. **Cut the wait where it lives:** the first READY in a wave waits 998 s and the last 412 s, and 90.23 % of filed→LANDED is pre-READY — so post readiness as early as the gate allows (green pytest on the pushed branch, then SEEN+READY in the same push) and treat the mirror wait of a 404-origin row as the pre-READY target, rather than tuning the 2.10 % lander tail | 5 | 5 | 4 | 5 | 4 | **23** |
| 3 | C. **Judge first-try and land integrity on named carriers only** — one commit names the row in `--all --grep`, single-create path log, blob equal at squash and HEAD, ancestor of HEAD, no FIX trace — and record that the READY sha's prefix-match is unrecoverable once the burst branch is deleted | 5 | 5 | 3 | 5 | 3 | **21** |
| 4 | D. **Censor per row when the relay is uneven:** name the censored rows (git11, git45 here) instead of filling their legs by analogy, and never compute a cohort mean over the relayed subset and attribute it to the wave | 4 | 5 | 3 | 5 | 3 | **20** |
| 5 | E. REJECTED: quote 164 s (squash→LANDED) as the row's READY→LANDED; carry wave-216b's rising band onto wave-228; blend the fused SEEN second with the READY second as if separately measured; or report filed→LANDED as a cohort latency metric | 1 | 1 | 2 | 1 | 1 | **6** |

**Winner: A.** Findings 1–3 decide it. This brief relayed a SEEN+READY second for
eight of ten seats, which turns the readiness leg from a band (the subject payload's
own convention, `0≤…≤206 s`) into a point ladder — and the ladder is strictly
ordered by arrival: 998 s for the first READY, 412 s for the last. The squash clock
is a different leg: 164 s here, 4.65× smaller, because the mainline study commit is
the lander's squash and post-dates the READY by 599 s. So the wave's wait is a
queue-depth/arrival-order effect whose lever is earlier readiness (B), not a faster
sweep, and the ladder's falling direction is the cadence sign
(2.2 − 4.7 s/seat) read from this wave's own clocks, the opposite of wave-216b's
rising 199→212 s. A costs one `git log` per wave freeze plus reading the relay
lines already in the brief, builds nothing new (K12), and breaks both traps at
once. C and D are the audit disciplines this file runs while A is not yet a
standing rule; E is refuted by Findings 1, 2, 5 and 6.

### First executable step (follow-up builder row)

On the next wave-freeze brief, for every flushed row print one line: seat | row id |
filed stamp (row-id decode) | relayed SEEN/READY second or CENSORED with the reason
| squash sha + committer clock (offset-converted) | hub LANDED second |
READY→LANDED point | READY→squash | squash→LANDED | arrival-order rank | the
wave's two cadences and its ladder direction | first-try carriers (commit count,
path log, blob equality, ancestor check). Checks: no squash clock is labelled
READY→LANDED anywhere in the file; every duration sums filed→LANDED on disjoint
legs; a censored row is named, never averaged into a cohort number; the ladder
direction names both cadences; the brief CHECK and the freshness checker pass on
the file; the full suite is green.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-8`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill10 brief — ten done seconds, wave window 21:43:03–21:43:23Z, eight relayed SEEN+READY instants, OPEN=0 probe 21:44:02Z, scoped landed >=971, other-open-rows (BURST-404) context | 2026-12-12 | row `t_261212214636b7175c` brief: git20 done 21:43:12Z, SEEN+READY 21:30:29Z, "BURST-404 origin" | tool (60 d) | E1/E7/E9/E12; wave-table hub and relay columns; always labelled B |
| S2 | Subject squash replay in-clone (committer clock converted from `-05:00`, parent, child, files, blob, subject row id, ancestor check) | 2026-12-12 | `9528bd3cca7c98f3a67241a8ddbaa96efe351c87` (`git show`/`git rev-parse` this run) | tool (60 d) | E4; Findings 1, 2, 7 |
| S3 | Landed file path log + blob identity (single create; `a5d94a05` at squash == HEAD) | 2026-12-12 | `git log -- studies/git20-wave216b-landing-1212.md`; `git rev-parse 9528bd3:`/`HEAD:` this run | tool (60 d) | E5; Findings 4, 7 |
| S4 | The 10-commit wave-228 squash run: brackets, contiguity and fill composition | 2026-12-12 | `c8da6f9`(21:40:11Z)–`c059b23`(21:40:53Z); brackets `a4d9b18`, `d6db29e`; tags `[fill4b]`×1 `[fill7]`×2 `[fill2c]`×1 `[fill17]`×2 `[fill6]`×1 `[fill19]`×3 | tool (60 d) | E10/E11; Findings 5, 6 |
| S5 | Sibling wave-228 commits with committer stamps, row-id decode and per-row carrier checks | 2026-12-12 | `c8da6f9`, `afad9e0`, `0ab3f99`, `e467189`, `9d98c8b`, `59dccb4`, `68ff1cb`, `c55022c`, `c059b23` (`git show`/`git log --all --grep` this run) | tool (60 d) | wave table; Findings 1, 4, 6 |
| S6 | Payload self-stated freezes (finished→squash window) | 2026-12-12 | `studies/git20-wave216b-landing-1212.md:19-22` (wall freeze 21:04:36Z; frozen HEAD `6f0e39b2` @ 20:40:25Z), tier F, sha/date re-measured | tool (60 d) | E13; finished→squash 2152 s |
| S7 | Note/gate code re-read this run (why READY seconds are NIC + the 404 path + the SEEN/READY push order) | 2026-12-12 | `burst/supervisor.py:472-476,530-538,102-106`; `superleader/ready_note.py:48-65`; `superleader/land_gate.py:51,110-159`; `.gitignore:8` | tool (60 d) | E3/E6/E14; Findings 2, 3, 7 |
| S8 | Subject payload's own per-wave-direction and finished→squash findings (one cycle earlier, same seat) | 2026-12-12 | `studies/git20-wave216b-landing-1212.md:165-196,198-236` (offsets rose 199→212 s; finished→squash 1071 s vs a 206 s lander leg) | method (2 y) | Findings 2, 5; winner A |
| S9 | Next audit in the same family: relayed READY points and the cadence-sign rule | 2026-12-12 | `studies/git18-wave230-landing-1212.md:1-40` (object `b378a12`, branch `burst/t_261212220515a851ee`; five of fourteen READY points 707–1054 s; ladder fell 195→187 s) | method (2 y) | Findings 1, 5; winner A |
| S10 | Mirror-chain grammar and the 404-origin leg pricing | 2026-12-12 | `studies/git7-mirror-recovery-landed-1212.md:11,47-49`; `studies/git17-pool-health-mirror-lag-1212.md:93-101` (BURST→mirror 1771 s = 64 % of the span) | method (2 y) | Finding 3; rank B |
| S11 | Row-id decode convention | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2 y) | E1/E11; chain origin |

Dated sources inside their class: S1–S11 = 11. Proven math (flagged, any age, not
counted): interval subtraction on one clock; leg share = leg / sum of disjoint
clock legs on one row; mean and range of one ladder; order test = absence of
inversions between two total orders paired by row id; cadence = span / seats.

## Risks and open questions

- **The hub done seconds and the relayed READY seconds stay B until a board note
  quote lands.** If a later board read contradicts E7 (21:43:12Z) or E6
  (21:30:29Z), the 763 s point, the ladder, the arrival-order test and the
  90.23 % share move; the structural READY bound and the git-measured legs (599 s
  relay→squash on the squash clock, 2152 s finished→squash on F→M) do not.
- **The SEEN and READY seconds are relayed fused.** 763 s is the point if the relay
  names the READY second and an upper bound if it names the SEEN second; the
  SEEN→READY interval itself is ≤ the relay's resolution and is not resolved here.
- **The READY sha each row named is a dead pointer.** `git rev-parse` on
  `burst/t_261212193306434bd9` and on the payload's own quoted READY sha is fatal,
  so the gate's prefix-match to the branch head cannot be re-verified after the
  burst branch is deleted; the land is verified instead by blob-equality, ancestor
  and single-create path log.
- **git11 and git45 are censored in every table.** Their brief relays are a 404
  instant plus a pulse-flip todo and a census todo respectively, so no READY leg is
  computed for them; any cohort statement here covers eight rows, never ten.
- **The arrival-order test uses eight relayed rows of ten.** git11 (position 3) and
  git45 (position 10) could break the 8-of-8 order match if their READY instants
  fall outside the relayed range; the censoring keeps that open rather than
  resolved.
- **The cadence-sign rule is tested on three small, different cohorts.** wave-228
  (ten rows), wave-216b (six), wave-204b (five) are not the same set; the rule is
  reported as three waves' own arithmetic, not a lander law.
- **`opencode.json` is pre-existing harness state**, modified before this row; it is
  never staged or committed here — the commit adds only this study file.

## FILES

studies/git20-wave228-landing-1212.md (new, this file only)

## Check lines

Recorded on this branch, 2026-12-12, each number the command's own output
(checker pass re-ran every one):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave228-landing-1212.md`
  -> `43` (floor >= 5 met; 11 dated sources in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave228-landing-1212.md --today 2026-12-12`
  -> `studies/git20-wave228-landing-1212.md: dated=11 oldest=2026-12-11 reference=2026-12-12`,
  exit 0, no STALE.
- Stand-down: `git log --all -- studies/git20-wave228-landing-1212.md` -> 0 commits before this write (E0).
- Scope: after commit, `git show --stat HEAD` -> 1 file changed (this study only); before commit
  `git status --short` was `?? studies/git20-wave228-landing-1212.md` plus ` M opencode.json`
  (pre-existing, never staged).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`, exit 0
  (two runs, 94.43 s and 92.79 s; identical counts).
- Independent numeric re-verification (second pass), all MATCH: committer 21:40:28Z + subject row id;
  `--all --grep` -> exactly 1 commit per row (10/10); ancestor-of-HEAD exit 0 (10/10); blob
  `a5d94a05` equal at squash and HEAD; READY→LANDED ladder 998/954/763/763/637/562/495/412 s;
  squash→LANDED ladder 172/168/168/166/164/161/158/157/155/150 s; chain legs 7043 / 599 / 164 /
  7806 s; finished→squash 2152 s; cadences 4.7 s/seat squash vs 2.2 s/seat flip.

## READY line

READY burst/t_261212214636b7175c — the content commit carries this study; the
branch tip at push adds this READY/check record on top of it. Content commit that
first carried this file on this branch: `f8d3040f4df976c1e1dfe43b4c802430591ef7ed`
(recorded after it was made; `git show --stat` -> 1 file, 454 insertions). CHECK
output is recorded above per done-when 3. Subject-row LANDED sha, recovered by
row-grep and verified in-clone: `9528bd3cca7c98f3a67241a8ddbaa96efe351c87` (row
`t_261212193306434bd9`, hub done 2026-12-12T21:43:12Z, clone committer
2026-12-12T21:40:28Z).