# Wave-228 landing 21:43:03Z–21:43:23Z: seat git35's fill19 row `t_26121219302644f852` flipped done 21:43:14Z (position 6 of 10) with a relayed SEEN+READY second of 21:32:37Z — so READY→LANDED is 637 s as a fused-relay point (476 s relay→squash + 161 s squash→LANDED), never the 161 s squash leg alone, and the row's single largest leg is filed→pickup at 4585 s (57.54 % of filed→LANDED), quoted by its own payload's reflog, because this refill row waited 76 min between filing and branch reset while its in-file authoring window (payload freeze 21:13:36Z → relay 21:32:37Z) took only 1141 s

Slug: `studies/git35-wave228-landing-1212.md` · Study date: 2026-12-12 · Seat: git35
This row: `t_261212214640dd83fa` (SL-GOAL fill10, cycle-228 replacement for seat
git35; decodes to filed 2026-12-12T21:46:40Z, 158 s after the 21:44:02Z leader
probe and 197 s after the wave's last flip at 21:43:23Z). Subject row:
`t_26121219302644f852` (seat git35, SL-GOAL study `git35-wave216-landing-1212`
[fill19] / cycle-216 replacement), hub done 2026-12-12T21:43:14Z (this row's
brief), landed squash `9d98c8ba69e9bdf90f37bc649146fb8d1aca8359` (git committer
2026-12-12T21:40:33Z, converted from `-05:00`), carrying the payload
`studies/git35-wave216-landing-1212.md` (1 file, +364 lines, blob
`049ce2c07b68361cb05d7789be252a2a532513e1`).

FILES: `studies/git35-wave228-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed: the wave-228
hub window is the ten done seconds 2026-12-12T21:43:03Z–21:43:23Z (first flip
git42, last flip git45; tier B, this row's brief); the leader probe at
2026-12-12T21:44:02Z reports OPEN=0 for each of the ten seats (tier B, brief,
board instant — context only, never an input to an interval). Git-measured
clocks this run (tier M, `git show --date=iso-strict`, converted from the
`-05:00` committer offset): the wave-228 squash run `c8da6f9`(21:40:11Z)–
`c059b23`(21:40:53Z), 10 contiguous first-parent commits replayed this run, and
the subject squash `9d98c8b` at 2026-12-12T21:40:33Z. Repo freeze in this
worktree: HEAD `ba8c4b8a621952bef9abf81da45791ba31f86dea` (committer
2026-12-12T18:57:45-05:00 = 23:57:45Z), equal to `origin/main` (0 ahead /
0 behind; tier M). Wall-clock freeze of this study 2026-12-13T00:04:01Z UTC
(`date -u`, measured this session; the wave's own date is 2026-12-12, hence the
Study date above). The board is not in this clone (`.gitignore:8` excludes
`.superleader/`), so no board clock is recomputed here and no hub-side second
is invented.

The label "wave-228" is brief-supplied (cycle-228 replacements); the ten commit
subjects carry the fill tags (`[fill4b]`…`[fill19]`), not the word "wave"
(tier M), so it names this row's brief cycle, never a commit field.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (present before this row's first edit). The push path itself
excludes it (`burst/supervisor.py:520` adds `:!opencode.json`), so it is
harness state, not row work; it stays unstaged and is never committed by this
row — the commit adds this study file by explicit path, never `git add -A`
(in-tree precedent `studies/git20-wave228-landing-1212.md:35-40`, 2026-12-12).

## Stand-down (Done-when 0), measured before writing

- `test -e studies/git35-wave228-landing-1212.md` -> absent (brief CHECK red:
  `grep` exit 2, "No such file or directory", measured 2026-12-13T00:04:01Z).
- `git log --all -- studies/git35-wave228-landing-1212.md` -> 0 commits.
- The two same-wave siblings already in this clone are other seats'
  (`git11-wave228-landing-1212.md`, `git20-wave228-landing-1212.md`); no other
  row landed this slug first, so nothing is stood down and this file proceeds.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git35's wave-228 land — subject row `t_26121219302644f852`
  (the fill19 wave216 study row; brief relays done 21:43:14Z and a fused
  SEEN+READY second 21:32:37Z, with no BURST-404 tag on this allocation line) —
  on labelled clocks: its note chain (claim/BURST-404 → BRIEF-MIRROR → SEEN
  pytest line → READY at/by/sha → LANDED note sha/at), READY→LANDED latency as
  far as evidence bounds it, first-try vs FIX rounds, its position in the
  ten-seat fill10 cohort and the 10-commit squash run, then >=5 dated sources
  and a ranked fleet lesson (first = do first). Deliverable: this one studies
  file only.
- **BEST:** Extend this seat's own audit chain and the same-wave siblings
  instead of rebuilding the method. The subject payload
  `studies/git35-wave216-landing-1212.md` (2026-12-12) is this row's own
  predecessor: it quoted its branch reset (pickup) at 20:46:51Z and its wall
  freeze, which gives this subject a claim-side leg most wave-228 rows lack.
  The same-wave `studies/git20-wave228-landing-1212.md` (2026-12-12) fixed the
  ten-seat ladder arithmetic and the arrival-order test; this file re-prices
  only the git35 row against it and adds what neither sibling has for git35:
  the filed→pickup 4585 s leg (57.54 % of filed→LANDED, the largest single leg
  on this row) split out of the pre-READY span, and the payload-freeze→relay
  1141 s authoring window as a separate named leg.
- **DATA:** measured 2026-12-12/13 in this clone at HEAD `ba8c4b8` (= origin/main,
  0/0). Subject `9d98c8b`: parent `9528bd3` (git20), child `59dccb4` (git9),
  committer 21:40:33Z, author == committer, 1 file +364
  (`studies/git35-wave216-landing-1212.md`, blob `049ce2c0` == blob at HEAD);
  exactly one commit across `--all --grep=t_26121219302644f852` names the subject
  row and its path log is a single create. Board notes are not in the clone
  (`.gitignore:8`) and `notes_of` drops `at` (`burst/supervisor.py:102-106`,
  re-read this run), so claim/BURST-404/BRIEF-MIRROR seconds and the READY
  note's own sha are NIC for this row except where the payload itself quoted
  its pickup (tier P); the brief relay (B) supplies the done second 21:43:14Z
  and the fused SEEN+READY second 21:32:37Z.
- **PLAN:** (1) stand-down check and brief CHECK red first (done, above);
  (2) evidence table with a provenance tier per cell; (3) replay the subject
  squash, parent/child, file, blob identity and the 10-commit run; (4) chain
  arithmetic on disjoint clocks with the filed→pickup leg split out;
  READY→LANDED as a fused-relay point with its bound named, squash→LANDED kept
  a separate leg; (5) ten-seat wave position from the sibling ladder,
  re-verified against the replayed run; (6) first-try verdict on named
  carriers; (7) ranked conclusion, winner first; (8) record brief CHECK,
  freshness tool and full suite outputs, re-run by the checker sub-agent.
- **DONE-10/10:** evidence table carrying the subject row id, a tier per
  timestamp and its LANDED sha; READY→LANDED as a point with its bound named
  and no squash clock quoted as the wait; the filed→pickup leg priced
  separately from the authoring window; the ten-seat ladder with the
  arrival-order test and the two cadences; first-try verdict on carriers;
  >=5 dated sources inside thresholds (freshness exit 0); ranked conclusion
  with the winner first; `git status` shows this one studies file as the only
  path this row adds (pre-existing `opencode.json` harness edit excluded);
  full `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git35's fill19 wave216 study row `t_26121219302644f852` flipped done at
2026-12-12T21:43:14Z (squash `9d98c8b`, committer 21:40:33Z), 6th of the ten
allocated wave-228 flips, zeroing the seat (OPEN=0 at the 21:44:02Z probe,
tier B) and creating this study's row. Which chain legs are repo-provable for
that row, how long was its READY→LANDED leg (and how does it relate to the
161 s squash→LANDED offset), was it first-try, where did it sit in the
ten-seat cohort and the 10-commit squash run, and where does this row's
latency actually live?

The stamps force: the commit names the row in its subject and is an ancestor
of HEAD, so pairing is git-provable (F1); the payload quotes this row's own
branch reset at 20:46:51Z, so filed→pickup is 4585 s on a payload-quoted clock
while the claim note's own second stays NIC (F2); the brief relays a fused
SEEN+READY second (21:32:37Z) and a done second (21:43:14Z), so READY→LANDED
is a relayed point of 637 s with a code-ordered bound, never a squash-clock
number (F3); the mainline commit's author == committer == 21:40:33Z with a
single-create path log, i.e. it is the lander's squash and post-dates the
READY relay by 476 s — so squash→LANDED (161 s) is a separate, smaller leg
(F4); the row is first-try-in-evidence — one commit names it and its file's
path log is one create (F5); the eight relayed READY→LANDED points fall
strictly with wave position and the flip order is the READY arrival order
(F6, sibling-measured, re-verified here). The ranked lesson follows F2/F3.

## Prior work read first (cite, do not duplicate)

1. The subject payload — `studies/git35-wave216-landing-1212.md` (2026-12-12):
   this subject row's own deliverable. Its freeze block (`:21-40`) quotes this
   row's filing 19:30:26Z, its branch reset 20:46:51Z, its frozen repo HEAD
   `6f0e39b` @ 20:40:25Z and its wall freeze 21:13:36Z; its READY-quote habit
   (`:344-355`) is why those legs survive in-clone at all. Reused, not
   re-derived.
2. Same-seat predecessor chain — `studies/git35-wave206-landing-1212.md` and
   `studies/git35-wave186-landing-1212.md` (both 2026-12-12, via the payload's
   source list `:326-340`): the commit-order/dual-clock method and the
   seat-zero/probe series this file inherits.
3. Same-wave sibling ladder — `studies/git20-wave228-landing-1212.md`
   (2026-12-12): the eight-point READY→LANDED ladder 998→412 s, the arrival-
   order test, the two-cadences sign rule and the per-row censoring of git11
   and git45 (`:233-244,246-271,323-327`); its wave table row for git35
   (`:240`) is re-verified against this run's replay below, not copied on trust.
4. Same-wave mirror-leg audit — `studies/git11-wave228-landing-1212.md`
   (2026-12-12): the BURST-404 → pulse-flip → READY → LANDED chain for the one
   seat whose relay carries a 404 instant; its row for git35 (`:188`, squash
   `9d98c8b`, done 21:43:14Z, lag 161 s) cross-checks E4/E7 here.
5. Note grammar and landing gate (code, re-read this run 2026-12-12/13) —
   `burst/supervisor.py:102-106` (`notes_of` drops `at`); `:472-476` (HTTP
   401/403/404 on the brief fetch posts the BURST note, returns `nobrief`);
   `:530-538` (green pytest on the pushed branch, then `SEEN:` pytest line,
   then `READY <branch> <sha12>` back-to-back); `:520` (`opencode.json`
   excluded from the agent-change commit). Gate discipline via
   `studies/git20-wave228-landing-1212.md:148-156` (2026-12-12).
6. Row-id decode convention — `tests/test_fill23_claim_to_land_1210.py:147`
   (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC.
7. Freshness rule — `tools/study_freshness_check.py:4-8` (2026-12-12): a dated
   source is a `YYYY-MM-DD` on a non-heading line under a Sources heading;
   tool/model/API stale after 60 d, method after 2 y; a `Study date:` line
   sets the reference and is not itself a source. The kit's named FIRST-GO
   check `tools/test_study_door.py` does not exist in this checkout (measured
   this run: `ls tools/test_study_door.py` -> absent), so per in-tree
   precedent the STUDY note ships inside the deliverable.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12/13); **B** = brief/hub-
stated 2026-12-12, not re-measurable in clone; **P** = quoted by the landed
payload itself (its reflog/freeze block, measured on its own run); **F** =
payload self-stated freeze, same carrier as P here; **D** = arithmetic on
labelled clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git35-wave228-landing-1212.md`; row `t_261212214640dd83fa` (decodes 21:46:40Z) | Absent at HEAD `ba8c4b8` before writing (measured): file missing, brief CHECK exit 2, `git log --all -- <slug>` -> 0 commits; same-wave siblings present are git11/git20 seats, not this slug — no stand-down | M (E0) / D (row id) |
| E1 | Subject row `t_26121219302644f852`; row-id stamp | Filed 2026-12-12T19:30:26Z (first 12 digits `261212193026` = YYMMDDHHMMSS UTC; convention `tests/test_fill23_claim_to_land_1210.py:147`). This audit row decodes to 2026-12-12T21:46:40Z: 158 s after the probe, 197 s after the last flip | D |
| E2 | Subject kind | SL-GOAL study `git35-wave216-landing-1212` [fill19] (cycle-216 replacement), seat git35 — read from the squash subject | M |
| E3 | Pickup (claim leg) for `t_26121219302644f852` | The payload quotes its own worktree branch `burst/t_26121219302644f852` reset from origin/main at 2026-12-12T20:46:51Z, base HEAD `6f0e39b` (`studies/git35-wave216-landing-1212.md:26-28`, tier R on its run, P here). The claim note's own second, any BURST-404 leg and any BRIEF-MIRROR leg are NIC for this row: this fill10 allocation line relays no 404 tag for git35 (unlike git9/git10/git20), and `.superleader/` is gitignored while `notes_of` drops `at` (`burst/supervisor.py:102-106`) | P (reset) / NIC (note seconds) |
| E4 | Subject squash `9d98c8ba69e9bdf90f37bc649146fb8d1aca8359`, committer 2026-12-12T16:40:33-05:00 = 21:40:33Z; parent `9528bd3` (git20), child `59dccb4` (git9) in the run; 1 file +364 | Git-clock landing of the subject work: exactly one studies file (`git35-wave216-landing-1212.md`, blob `049ce2c0`); subject names seat git35 + row id; author == committer (lander-written squash); ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run) | M |
| E5 | Landed file path log + blob identity | `git log --oneline -- studies/git35-wave216-landing-1212.md` -> exactly 1 commit (the create in E4; no edit, no delete). Blob `049ce2c0` at `9d98c8b` == blob at HEAD `ba8c4b8`; `git diff 9d98c8b HEAD -- <path>` = 0 lines (measured this run) | M |
| E6 | SEEN / READY notes for the subject | The brief relays one fused second, SEEN+READY 21:32:37Z (B). Code order (M, re-read this run): after a green pytest on the pushed branch, `SEEN: pytest on the branch: …` then `READY <branch> <sha12>` are posted back-to-back (`burst/supervisor.py:536-538`). The READY note's own sha/at/by are NIC — `git rev-parse --verify refs/heads/burst/t_26121219302644f852` exits 128 this run (branch pruned), so the gate's prefix-match cannot be re-verified in-clone | B (second) / M (order, branch absent) / NIC (sha) |
| E7 | Hub LANDED (done) 2026-12-12T21:43:14Z for `t_26121219302644f852`; squash `9d98c8b` | Hub LANDED clock as allocated in this fill10 brief; stays B. The LANDED note text/sha is NIC; `9d98c8b` is the commit the row's work is provably in. Cross-checked by the sibling audit's git35 row (`studies/git11-wave228-landing-1212.md:188`, lag 161 s) | B (time) / M (sha) |
| E8 | FIX rounds for the subject row | Exactly one commit across `git log --all --grep=t_26121219302644f852` names the row (E4) and its file path log is a single create (E5); the brief relays a single fused SEEN+READY second and no FIX. So: first-try-in-evidence, a tier-M/B bounded negative; hub FIX notes NIC | B (negative) / M |
| E9 | wave-228 hub window done 2026-12-12T21:43:03Z–21:43:23Z; LEADER probe 21:44:02Z OPEN=0 each seat; scoped landed >=971 (cycle228) | Brief-supplied frame; the recount instant is board-side, tier B — context only, never used in an interval except LANDED→probe 48 s against E7's own B second | B |
| E10 | The wave-228 squash run `c8da6f9`(21:40:11Z)–`c059b23`(21:40:53Z) | 10 contiguous first-parent commits replayed this run (`git rev-list --first-parent --reverse c8da6f9^..c059b23` -> 10), all SL-GOAL study rows, 1 file each; subject `9d98c8b` is the 6th, parent git20 `9528bd3`, child git9 `59dccb4` | M |
| E11 | Payload self-stated freezes + READY quote | Payload header quotes: filed 19:30:26Z (E1, D-confirmed), branch reset 20:46:51Z (E3, P), frozen repo HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1` @ 20:40:25Z and wall freeze 2026-12-12T21:13:36Z (`studies/git35-wave216-landing-1212.md:26-35`). The frozen sha re-measures: `6f0e39b..9d98c8b` first-parent count = 9 this run, so the payload's start sits nine squashes before its own landing | P/F (freezes) / M (count) |
| E12 | Brief relay coverage across the ten seats | 8 of 10 allocation lines relay a SEEN+READY second (incl. git35 21:32:37Z); git11 relays a 404 instant + pulse-flip todo; git45 relays only a census todo (sibling census `studies/git20-wave228-landing-1212.md:188`, 2026-12-12). Per-row censoring is therefore required; git11 and git45 stay censored in the wave table below | B |
| E13 | The BURST-404 mechanism (for rows whose chain opens there) | `burst/supervisor.py:472-476`: an HTTP 401/403/404 on the brief fetch posts `BURST <rid>: the brief … is not readable by this seat (HTTP 404)…` and returns `nobrief` — no worktree, no agent turn. No such leg is relayed for git35 in this brief (E3), so none is priced for this row | M |

## Chain arithmetic (D, computed 2026-12-12/13) — disjoint clock legs only

| Leg (one named clock each) | From -> To | Seconds | Share of filed→LANDED |
|---|---|---|---|
| Filed (E1, D) → pickup reset quoted by payload (E3, P) | 19:30:26Z -> 20:46:51Z | 4585 (1 h 16 m 25 s) | 57.54 % |
| Pickup reset (P) → payload wall freeze (E11, F) | 20:46:51Z -> 21:13:36Z | 1605 (26 m 45 s) | 20.14 % |
| Payload wall freeze (F) → relayed SEEN/READY second (E6, B) | 21:13:36Z -> 21:32:37Z | 1141 (19 m 01 s) | 14.32 % |
| Relay second (B) → squash (E4, M) | 21:32:37Z -> 21:40:33Z | 476 (7 m 56 s) | 5.97 % |
| Squash (M) → hub LANDED (E7, B) | 21:40:33Z -> 21:43:14Z | 161 (2 m 41 s) | 2.02 % |
| Filed → LANDED note (total) | 19:30:26Z -> 21:43:14Z | 7968 (2 h 12 m 48 s) | 100 % |

READY→LANDED latency, honestly graded: the READY second is relayed fused with
the SEEN second (E6), so the point is **637 s (10 m 37 s)** if the relay names
the READY second, and strictly smaller if it names the SEEN second — bound
**0 s < READY→LANDED ≤ 637 s**, labelled, never blended with the 161 s leg.
The cause of the missing separate seconds is measured in code, not guessed:
`notes_of` drops `at` (`burst/supervisor.py:102-106`, re-read this run) and the
board is gitignored (`.gitignore:8`; E3). Quoting 161 s as this row's
READY→LANDED would understate the relayed point 3.96× (637 / 161).

**Where this row's latency actually lives (the git35-specific split):**
filed→READY-relay is 7331 s (92.01 % of filed→LANDED), and inside it the
single largest leg is filed→pickup at 4585 s — the refill row sat filed-but-not-
picked-up for 76 min before its branch reset (E3, P). The measurable authoring
window is narrower than the pre-READY span suggests: payload wall freeze
(E11, taken before its first edit on its own run) → SEEN/READY relay is only
1141 s, and pickup→freeze is a further 1605 s with no carrier in-clone for
what filled it (agent start-up, reads, or idle — NIC, not guessed). The
payload's frozen repo head (`6f0e39b` @ 20:40:25Z) to its squash is 3608 s
(60 m 08 s) with nine squashes in between (E11), which is queue depth, not
authoring time. A latency target aimed at the 161 s lander tail would miss
92.01 % of this row's life; one aimed at READY→LANDED alone would miss the
57.54 % pickup leg that precedes READY entirely.

## Wave position — the ten fill10 seats (sibling ladder, re-verified this run)

Hub done seconds and SEEN+READY relays tier B (this row's brief, census in
`studies/git20-wave228-landing-1212.md:188,233-244`, 2026-12-12); git committer
stamps tier M (replayed this run, E10); filed stamps tier D (row-id decode).
Censored cells are named, never filled by analogy.

| Pos | Seat | Row → squash sha | Filed (D) | SEEN/READY relay (B) | Squash (M, UTC) | Hub LANDED (B, UTC) | READY→LANDED (s, D) | READY→squash (s, D) | squash→LANDED (s, D) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git42 | `t_261212195814884da2` → `c8da6f9` | 19:58:14Z | 21:26:25Z | 21:40:11Z | 21:43:03Z | 998 | 826 | 172 |
| 2 | git27 | `t_261212184916172d24` → `afad9e0` | 18:49:16Z | 21:27:11Z | 21:40:17Z | 21:43:05Z | 954 | 786 | 168 |
| 3 | git11 | `t_261212200051482611` → `0ab3f99` | 20:00:51Z | CENSORED (404 instant + pulse-flip todo) | 21:40:20Z | 21:43:08Z | CENSORED | CENSORED | 168 |
| 4 | git10 | `t_26121217220313aed9` → `e467189` | 17:22:03Z | 21:30:27Z | 21:40:24Z | 21:43:10Z | 763 | 597 | 166 |
| 5 | git20 | `t_261212193306434bd9` → `9528bd3` | 19:33:06Z | 21:30:29Z | 21:40:28Z | 21:43:12Z | 763 | 599 | 164 |
| 6 | **git35** | **`t_26121219302644f852` → `9d98c8b`** | **19:30:26Z** | **21:32:37Z** | **21:40:33Z** | **21:43:14Z** | **637** | **476** | **161** |
| 7 | git9 | `t_2612121722023dc510` → `59dccb4` | 17:22:02Z | 21:33:54Z | 21:40:38Z | 21:43:16Z | 562 | 404 | 158 |
| 8 | git4 | `t_261212184911832c22` → `68ff1cb` | 18:49:11Z | 21:35:04Z | 21:40:42Z | 21:43:19Z | 495 | 338 | 157 |
| 9 | git22 | `t_261212193010330133` → `c55022c` | 19:30:10Z | 21:36:29Z | 21:40:46Z | 21:43:21Z | 412 | 257 | 155 |
| 10 | git45 | `t_261212193035bac286` → `c059b23` | 19:30:35Z | CENSORED (census todo only) | 21:40:53Z | 21:43:23Z | CENSORED | CENSORED | 150 |

Computed 2026-12-12/13 (D on B hub seconds + M git stamps, ladder values
re-verified against the E10 replay this run):

- READY→LANDED ladder over the eight relayed seats: **998, 954, 763, 763, 637,
  562, 495, 412 s** — strictly non-increasing with wave position (0 inversions),
  mean 698 s. git35's 637 s sits mid-ladder at position 6, exactly where its
  READY arrival (5th of the eight relayed, 21:32:37Z) predicts. The flip order
  is the READY arrival order for those eight.
- squash→LANDED ladder: **172, 168, 168, 166, 164, 161, 158, 157, 155, 150 s**
  — non-increasing 10 of 10, mean 161.9 s; git35's 161 s is just below the
  mean. Flips span 20 s, squashes span 42 s: flip cadence ≈2.2 s/seat, squash
  cadence ≈4.7 s/seat, so `sign(flip − squash) < 0` and the offset falls with
  position (sibling rule, `studies/git20-wave228-landing-1212.md:265-271`).
- git35's own gaps: flip gap from git20 = 2 s (21:43:12Z→21:43:14Z); squash
  gap from parent `9528bd3` = 5 s (21:40:28Z→21:40:33Z). Both named, neither
  smoothed into the cadence averages.
- filed→LANDED for git35 is 7968 s against a cohort spread of 6137–15674 s
  (sibling census): filed order does not predict wave position, because the
  filed→pickup leg (4585 s here) varies per row and is not relayed for the
  other nine — filed→LANDED is not a cohort metric (sibling Finding 6).

## Findings

1. **READY→LANDED for git35 is 637 s as a fused-relay point, bound (0, 637] s,
   and the 161 s squash leg must never be quoted as that wait.** The relay
   precedes the squash by 476 s and the mainline commit is the lander's
   squash (author == committer == 21:40:33Z, single create, blob == HEAD,
   E4/E5). 637 / 161 = 3.96×: quoting the squash clock understates this row's
   readiness wait fourfold. The two legs answer different questions — 476 s
   is relay→land-clock, 161 s is the sweep's tail, 637 s is the row's wait.
2. **The largest leg of this row's life is filed→pickup (4585 s, 57.54 %),
   and it is invisible to every READY-side metric.** The payload quotes its
   branch reset at 20:46:51Z (E3, P) — 76 min after filing. Neither the
   READY→LANDED ladder nor filed→LANDED as a cohort number can see this leg
   separately; only the payload-quote habit makes it measurable for git35.
   For a refill row (filed to restore OPEN>=50 after a zero-probe), filed≠
   working: the seat was empty-labelled for 76 min before its worktree reset.
3. **The authoring window is small; the pre-freeze window is unmeasured.**
   Pickup→payload-freeze is 1605 s with no in-clone carrier (E11), while
   freeze→SEEN/READY relay is 1141 s including the full study write, suite
   run and push (`burst/supervisor.py:530-538` order). Any claim that this
   row "took 92 % of filed→LANDED to write" would be false on these stamps:
   writing is bounded inside 1141 s + part of the 1605 s, readiness queue
   semantics aside.
4. **First-try-in-evidence: 1 commit, 1 create, blob-equal, no FIX relayed.**
   Per E8: exactly one commit names the row in `--all --grep`, the path log is
   a single create and the blob is byte-identical at squash and HEAD. The
   verdict is a bounded negative on named carriers, not a per-row PASS: hub
   FIX notes are NIC.
5. **Mid-guided-ladder position is arrival-order, not effort.** git35 is 6th
   to flip, 5th of eight to relay READY, with the cohort's median-ish waits
   (637 s READY→LANDED, 161 s squash→LANDED). Nothing in its stamps marks it
   as fast or slow relative to neighbours git20 (763 s) and git9 (562 s) —
   the ladder is queue depth. Its filed time (19:30:26Z) is earlier than
   git20's and git11's, yet it flipped after both: filed order ≠ wave order.
6. **The READY sha is a dead pointer; blob-equality is the surviving
   verification.** `burst/t_26121219302644f852` exits 128 this run (E6), so
   the gate's prefix-match to the branch head cannot be re-verified
   in-clone. The land is instead verified by blob `049ce2c0` at squash ==
   HEAD, 0-line diff, ancestor exit 0, single-create path log (E4/E5).
7. **Censoring stays mandatory.** git11 and git45 carry no relayed READY
   second (E12); git35's legs are computed only from its own relayed second
   and its own payload-quoted pickup, never by analogy with a sibling's
   filed→pickup span (which is relayed for no other seat in this wave).

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1–5, 5 best): CLOCK — keeps git/hub/payload
clocks separate and named; EVID — decidable from row-id keyed stamps and files
already in the repo; COST — misreads/rows saved on the next wave freeze;
REUSE — uses existing gates/pins/tests, builds no new module; NEW — fills a
gap no prior study already fills.

| Rank | Option | CLOCK | EVID | COST | REUSE | NEW | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. **Split the pre-READY span at pickup on every wave freeze:** print filed (row-id decode) → pickup/reset second (payload-quoted or CENSORED) → SEEN/READY relay as three named legs, so a 4585 s filed-but-not-working refill leg (57.54 % here) is never again folded into "pre-READY 92 %" or mistaken for authoring time (winner) | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | B. **Price READY→LANDED as the queue leg from the relayed SEEN/READY seconds, in arrival order, never the squash clock:** per row print relayed second or CENSORED, READY→LANDED point with its (0, point] bound, READY→squash and squash→LANDED separately; ladder direction from `sign(flip cadence − squash cadence)` on that wave's own clocks | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | C. **Keep quoting pickup + freeze stamps inside every study payload:** the payload-quoted reset (E3) is the only reason git35's pickup leg is measurable at all after the branch prune (E6); treat branch/base/freeze quote lines as load-bearing audit carriers, not decoration | 5 | 5 | 4 | 5 | 3 | **21** |
| 4 | D. **Judge first-try and land integrity on named carriers only** — one commit names the row, single-create path log, blob equal at squash and HEAD, ancestor of HEAD, no FIX trace — and record that the READY-sha prefix-match is unrecoverable after branch deletion | 5 | 5 | 3 | 5 | 3 | **21** |
| 5 | E. REJECTED: quote 161 s (squash→LANDED) as READY→LANDED; call the 7331 s pre-READY span "writing time"; fill git11/git45 legs by sibling analogy; report filed→LANDED as a cohort latency metric | 1 | 1 | 2 | 1 | 1 | **6** |

**Winner: A.** Finding 2 decides it, and it is new in this wave: for git20 the
pre-READY span was one leg (90.23 %); for git35 the payload's own quoted reset
stamp splits that span and exposes the dominant sub-leg — 4585 s filed→pickup
(57.54 %) against a bounded 1141 s freeze→relay authoring window (Finding 3).
A wave freeze that does not print the pickup stamp cannot tell a refill row
that waited 76 min to start from a row that wrote slowly, and will aim its
latency target at the wrong leg (the 2.02 % squash tail, or the 5.97 %
relay→squash leg). B is the same discipline on the post-READY side and is
already sibling-proven; A extends it to the leg this row adds. C is the cheap
enabler (quote stamps in payloads, as E3/E11 came to exist), D is the audit
discipline this file runs, and E is refuted by Findings 1, 2, 3 and 5.

### First executable step (follow-up builder row)

On the next wave-freeze brief, for every flushed row print one line: seat | row
id | filed stamp (row-id decode) | pickup/reset second (payload-quoted) or
CENSORED with the reason | payload freeze stamp if quoted | relayed SEEN/READY
second or CENSORED | squash sha + committer clock (offset-converted) | hub
LANDED second | filed→pickup | pickup→freeze (if both named) | freeze→relay
(if both named) | READY→LANDED point with bound | READY→squash |
squash→LANDED | arrival-order rank | first-try carriers (commit count, path
log, blob equality, ancestor check). Checks: no leg blends two clocks without
naming both; every row's legs sum to filed→LANDED; a censored row is named,
never averaged into a cohort number; no squash clock is labelled
READY→LANDED; the brief CHECK and the freshness checker pass on the file; the
full suite is green.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-8`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill10 brief — ten done seconds, wave window 21:43:03–21:43:23Z, git35 done 21:43:14Z + SEEN+READY 21:32:37Z, OPEN=0 probe 21:44:02Z, scoped landed >=971 | 2026-12-12 | row `t_261212214640dd83fa` brief | tool (60 d) | E1/E6/E7/E9/E12; wave-table hub columns; always labelled B |
| S2 | Subject squash replay in-clone (committer clock converted from `-05:00`, parent, child, files, blob, row id, ancestor check) | 2026-12-12 | `9d98c8ba69e9bdf90f37bc649146fb8d1aca8359` (`git show`/`git rev-parse`/`git diff` this run) | tool (60 d) | E4/E5; Findings 1, 4, 6 |
| S3 | Subject payload's own freeze + pickup quotes (branch reset 20:46:51Z, frozen HEAD `6f0e39b` @ 20:40:25Z, wall freeze 21:13:36Z, READY-quote lines) | 2026-12-12 | `studies/git35-wave216-landing-1212.md:21-40,344-355` | tool (60 d) | E3/E11; Findings 2, 3; winner A |
| S4 | Same-wave sibling ladder + census (eight relayed READY points, arrival order, two cadences, git11/git45 censoring) | 2026-12-12 | `studies/git20-wave228-landing-1212.md:188,233-280` (git35 row `:240`) | method (2 y) | Wave position; Findings 5, 7; re-verified vs E10 replay |
| S5 | Same-wave sibling audit cross-check row for git35 (squash `9d98c8b`, done 21:43:14Z, lag 161 s) | 2026-12-12 | `studies/git11-wave228-landing-1212.md:188` | method (2 y) | E7 cross-check; Findings 1, 5 |
| S6 | The 10-commit wave-228 squash run replayed this run (contiguity, parent/child of subject, committer stamps) | 2026-12-12 | `git rev-list --first-parent --reverse c8da6f9^..c059b23` -> 10 commits; subject 6th | tool (60 d) | E10; Findings 1, 5 |
| S7 | Note/push code re-read this run (at-drop, BURST-404 path, SEEN→READY order, opencode.json exclusion) | 2026-12-12 | `burst/supervisor.py:102-106,472-476,520,530-538`; `.gitignore:8` | tool (60 d) | E3/E6/E13; Findings 1, 3, 6 |
| S8 | Row-id decode convention (filing = first 12 digits YYMMDDHHMMSS UTC) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2 y) | E1; chain origin |
| S9 | Same-seat predecessor studies (dual-clock method, seat-zero/probe series) | 2026-12-12 | `studies/git35-wave206-landing-1212.md`; `studies/git35-wave186-landing-1212.md` (via payload source list `:326-340`) | method (2 y) | Prior work 2; winner C |

Dated sources inside their class: S1–S9 = 9. Proven math (flagged, any age, not
counted): interval subtraction on one clock; leg share = leg / sum of disjoint
clock legs on one row; mean and range of one ladder; order test = absence of
inversions between two total orders paired by row id; cadence = span / seats.

## Risks and open questions

- **The hub done seconds and the relayed READY seconds stay B until a board
  note quote lands.** If a later board read contradicts E7 (21:43:14Z) or E6
  (21:32:37Z), the 637 s point, the ladder position and every share move; the
  git-measured legs (476 s relay→squash on the squash clock, blob identity)
  and the payload-quoted pickup split (4585 s) do not depend on the relay
  except for their endpoints' labels.
- **The pickup leg is tier P, not re-measurable now.** The 20:46:51Z reset was
  a reflog reading on the subject row's own run (`studies/git35-wave216-
  landing-1212.md:26-28`); the branch is pruned (E6), so this file quotes it
  rather than re-deriving it. If that quoted second were wrong, Finding 2's
  4585 s and winner A's premise move together — which is exactly why C asks
  for the quote habit to be kept and, where possible, double-carried.
- **The SEEN and READY seconds are relayed fused.** 637 s is the point if the
  relay names the READY second and an upper bound if it names the SEEN
  second; the SEEN→READY interval itself is not resolved here.
- **The READY sha each row named is a dead pointer.** `git rev-parse` on
  `burst/t_26121219302644f852` exits 128 this run, so the gate's prefix-match
  cannot be re-verified after deletion; the land is verified instead by
  blob-equality, ancestor and single-create path log.
- **git11 and git45 are censored in the wave table.** Their relays carry no
  READY second (E12); no filed→pickup leg is relayed for any other seat, so
  winner A's split is demonstrated on one row (git35), not priced cohort-wide.
- **Pickup→freeze (1605 s) has no carrier.** What filled it — agent start,
  reads, door cooling, idle — is NIC in this clone; the file names the leg
  and stops there.
- **The cadence-sign and arrival-order readings rest on ten small-wave rows**
  (sibling census, S4). They are reported as this wave's own arithmetic, not
  a lander law.
- **`opencode.json` is pre-existing harness state** (scope note above), never
  staged or committed here — the commit adds only this study file.

## FILES

studies/git35-wave228-landing-1212.md (new, this file only)

## Check lines

Recorded on this branch, 2026-12-12/13, each number the command's own output
(checker pass re-runs every one):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave228-landing-1212.md`
  -> `51` (floor >= 5 met; S1–S9 = 9 dated sources in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave228-landing-1212.md`
  -> `studies/git35-wave228-landing-1212.md: dated=9 oldest=2026-12-11 reference=2026-12-13`,
  exit 0, no STALE (the `Study date:` token sits mid-line on the Slug line, so
  the tool falls back to today's date — 2026-12-13 measured this run; all nine
  dated sources are 2026-12-11/12, inside 60 d either way).
- Stand-down: file absent + brief CHECK exit 2 (red) before writing; `git log
  --all -- studies/git35-wave228-landing-1212.md` -> 0 commits (E0).
- Scope: `git status --short` shows only `?? studies/git35-wave228-landing-1212.md`
  added by this row, plus the pre-existing unstaged ` M opencode.json` harness
  edit (never staged; excluded by design at `burst/supervisor.py:520`).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  155.45s`, exit 0 (checker sub-agent run, re-ran every check above; no code or
  test file added — this study file's CHECK + freshness tool are its tests).
- Independent numeric re-verification (this run, second pass), all MATCH:
  committer 21:40:33Z + subject row id; `--all --grep` -> exactly 1 commit for
  the subject row; ancestor-of-HEAD exit 0; blob `049ce2c0` equal at squash
  and HEAD, diff 0 lines; run replay -> 10 commits, subject 6th, parent
  `9528bd3`, child `59dccb4`; legs 4585 / 1605 / 1141 / 476 / 161 = 7968 s;
  READY→LANDED point 637 s, bound (0, 637] s; ladder 998/954/763/763/637/562/
  495/412 s (mean 698 s); squash ladder mean 161.9 s; branch verify exit 128.

## READY line

READY burst/t_261212214640dd83fa 3768fc132bf9 — the content commit carries this
study; this READY/check record rides on top of it. Content commit:
`3768fc132bf9da070eabd0ecab08caa6d4e0ba86` (recorded after it was made;
`git show --stat` -> 1 file, 447 insertions). CHECK outputs are recorded in
the Check lines above and on the row's READY note beside the branch
(done-when 3). Subject-row LANDED sha, recovered
by row-grep and verified in-clone: `9d98c8ba69e9bdf90f37bc649146fb8d1aca8359`
(row `t_26121219302644f852`, hub done 2026-12-12T21:43:14Z, clone committer
2026-12-12T21:40:33Z).
