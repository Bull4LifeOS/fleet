# Wave-228 landing 21:43:03Z–21:43:23Z: seat git4's fill7 row `t_261212184911832c22` flipped done 21:43:19Z (8th of 10 on both clocks) with a fused SEEN+READY relay at 21:35:04Z — READY→LANDED ≤495 s (495 s as the READY-named point, 338 s of it before the squash), squash→LANDED 157 s, first-try consistent on named carriers and nowhere else

Slug: `studies/git4-wave228-landing-1212.md` · Date: 2026-12-12 · Seat: git4
This row: `t_261212214629cef61b` (SL-GOAL fill10, cycle-228 replacement for seat
git4; decodes to filed 2026-12-12T21:46:29Z, 3 m 27 s after the wave's last flip
and 2 m 27 s after the leader probe). Subject row: `t_261212184911832c22`
(seat git4, SL-GOAL study `git4-wave212-landing-1212` [fill7]), hub done
2026-12-12T21:43:19Z (this row's brief), landed squash
`68ff1cb73988faec7fdaaefb304ef93ff36ba96b` (git committer
2026-12-12T16:40:42-05:00 = 21:40:42Z), carrying the payload
`studies/git4-wave212-landing-1212.md` (1 file, +458 lines, single create).

FILES: `studies/git4-wave228-landing-1212.md` (new; the only file this row adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit, read 2026-12-12; 1-line
model/config block, key stays an `{env:…}` indirection). It is not this row's
work and is never committed by it — in-tree precedent
`studies/git4-wave212-landing-1212.md:10-13` (2026-12-12) and
`studies/git11-wave228-landing-1212.md:7-11` (2026-12-12).

Stand-down check (Done-when 0, measured 2026-12-12 this run): this slug is
absent (`ls studies/git4-wave228-landing-1212.md` → no such file; the only
wave228 studies in-tree are the git11 and git20 siblings). No sibling landed
this slug first, so this study proceeds.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit seat git4's just-landed row `t_261212184911832c22` (done
  2026-12-12T21:43:19Z, SEEN+READY 2026-12-12T21:35:04Z per the brief) as
  fill10's study for the seat zeroed by the 2026-12-12T21:43:03Z–21:43:23Z
  ten-row landing wave (leader probe 2026-12-12T21:44:02Z: OPEN=0 each).
  Chain: claim/BURST-404 → BRIEF-MIRROR → SEEN pytest line → READY at/by/sha →
  LANDED note sha/at; READY→LANDED latency; first-try or FIX-rounds; ≥5 dated
  sources; ranked conclusion (first = do first).
- **BEST:** Extend the same-seat tier discipline (M/B/D/NIC) and the two-clock
  pairing from `studies/git4-wave212-landing-1212.md` (2026-12-12, the subject
  payload itself) and the wave-228 sibling audits
  `studies/git20-wave228-landing-1212.md` (2026-12-12) and
  `studies/git11-wave228-landing-1212.md` (2026-12-12). Build nothing new
  (K12): the only new evidence this cut adds is git4's own position in the
  ladder (8th of 10, 495 s) read off clocks already replayed in those files.
- **DATA:** Row-id filing decode (D); brief-relayed fused SEEN+READY and hub
  done seconds (B); payload's own CHECK/READY stanza (M-text, in the landed
  file); git replay of the squash chain `c8da6f9`..`c059b23` and the subject
  `68ff1cb` (M); `burst/supervisor.py:102-106` code for why hub note seconds
  are not in this clone (M). Claim/404/mirror/FIX legs for this row: absent
  from brief allocation and from every in-tree hit — graded NIC, never filled.
- **PLAN:** (1) Evidence table, one row per chain leg, graded per leg.
  (2) Derived intervals, disjoint legs only, shares of filed→LANDED.
  (3) Wave position: git4's latencies against the ten-commit chain.
  (4) First-try verdict on named carriers only. (5) ≥5 dated sources,
  ranked conclusion, CHECK, suite run.
- **DONE-10/10:** Evidence table with timestamps + LANDED sha; READY→LANDED
  latency with its bound; first-try/FIX graded, not asserted; ≥5 dated
  sources; ranked conclusion (first = do first); `git status` shows only
  this studies file added by this row; CHECK grep count ≥5 recorded;
  full `python3 -m pytest -q` green with its last line carried verbatim.

## Question

What does in-repo evidence prove about seat git4's fill7 row
`t_261212184911832c22` — its note chain, its READY→LANDED wait inside the
wave-228 landing, and whether it landed first-try — and what is the ranked
fleet lesson (first = do first)?

## Freeze times, each named on the line that uses it, never smoothed

- Wave-228 hub window: ten done seconds 2026-12-12T21:43:03Z–21:43:23Z
  (tier B, this row's brief); leader probe 2026-12-12T21:44:02Z, OPEN=0 for
  each of the ten seats (tier B, context only, never an interval input).
- Git clocks this run (tier M, `git show --date=iso-strict` equivalent,
  converted from the `-05:00` committer offset; a naive `…Z` rendering of the
  local clock is a false suffix — every git second below is offset-converted):
  wave-228 squash run `c8da6f9` (21:40:11Z)..`c059b23` (21:40:53Z), 10
  contiguous commits; subject squash `68ff1cb` at 2026-12-12T21:40:42Z.
- Repo freeze in this worktree: HEAD `2136e2878466b28b5be30016377e6b8ee926807d`
  (short `2136e28`), committer 2026-12-12T18:41:11-05:00 = 23:41:11Z (tier M).
- Wall-clock freeze of this study: 2026-12-13T00:02:12Z (`date -u`, measured
  this session, tier M).
- The board is not in this clone (`.gitignore:8` excludes `.superleader/`), so
  no hub note second is recomputed here and none is invented.

## Evidence boundary

- **M (measured in git/code this run):** squash shas, committer stamps, diff
  shapes, the one-commit `--all --grep` count for the subject row id, the
  ten-commit wave chain order/stamps, `burst/supervisor.py:102-106`
  (`notes_of` drops the event `at` — the code-level cause of every NIC
  hub-second leg below).
- **B (brief-relayed hub tier):** fused SEEN+READY second 21:35:04Z, hub done
  21:43:19Z, wave window and probe. Brief tier is the only source for hub
  seconds; a fused second is never split.
- **D (decoded/derived):** filing stamps from row-id digits
  (`t_261212184911832c22` → 2026-12-12T18:49:11Z; decode validated in
  `tests/test_fill23_claim_to_land_1210.py`, 2026-12-10); all interval
  arithmetic.
- **NIC (not in clone):** claim second, any BURST-404 / BRIEF-MIRROR second
  for this row, the separate SEEN and READY seconds, READY byline, FIX notes,
  LANDED note text. The brief allocates git4 no 404 leg (its 404-origin seats
  are git9/git10/git20; git11's re-claim leg is its own audit), and repo-wide
  grep ties this row id to no BURST/BRIEF-MIRROR term.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filed | 2026-12-12T18:49:11Z (`t_261212184911832c22` digits) | D | Row existed from 18:49:11Z; start of the filed→LANDED clock | Who claimed it, or when |
| 2 | Claim | — | NIC | Nothing; no relay, no in-clone note | Any claim latency |
| 3 | BURST-404 → BRIEF-MIRROR | — (no leg allocated to git4; 0 in-tree hits tie the row id to either term) | NIC | The 404/mirror path did not open this row's chain as relayed | That no 404 ever occurred hub-side |
| 4 | SEEN (pytest green line) | fused with #5 at 2026-12-12T21:35:04Z | B | A green/SEEN instant exists at or before the fused relay second | The separate SEEN second or its pytest text (payload CHECK, leg 5, is the in-file record) |
| 5 | READY at/by/sha | relay second 21:35:04Z (B); content `READY burst/t_261212184911832c22 698a673` at `studies/git4-wave212-landing-1212.md:452` (M-text); byline NIC | B/M | The row declared READY naming branch `burst/t_261212184911832c22` and head-parent sha `698a673` | The separate READY second/byline; `698a673` is a deleted burst head, unresolvable in this clone |
| 6 | LANDED squash | `68ff1cb73988faec7fdaaefb304ef93ff36ba96b`, committer 2026-12-12T21:40:42Z, 1 file +458, single create | M | Lander's mainline commit exists, is an ancestor of HEAD, carries exactly the payload file | The hub flip instant (leg 7) |
| 7 | LANDED hub flip | 2026-12-12T21:43:19Z | B | Row flipped done; 8th of the ten wave flips | The LANDED note's text/byline |

Payload CHECK record (leg 4/5 corroboration, M-text): the landed file's own
CHECK block (`studies/git4-wave212-landing-1212.md:435-448`, 2026-12-12)
records its grep count, freshness-tool pass and full-suite line
(`5093 passed, 4 skipped, 312 xfailed`) — the record this row's SEEN leg
rests on; the hub SEEN note itself is NIC.

## Derived intervals (D on B+M legs above) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed→LANDED |
|---|---|---|
| Filed (D) → fused SEEN/READY relay (B) | 9953 s (2 h 45 m 53 s) | 95.26 % |
| Relay second (B) → squash (M) | 338 s (5 m 38 s) | 3.24 % |
| Squash (M) → hub LANDED (B) | 157 s (2 m 37 s) | 1.50 % |
| Filed → LANDED (total) | 10448 s (2 h 54 m 08 s) | 100 % |

READY→LANDED latency, honestly graded: the relay second is fused SEEN+READY,
so the point value **495 s (8 m 15 s)** holds only if the relay names the
READY second; if it names the SEEN second the true wait is strictly smaller.
Bound: **0 s < READY→LANDED ≤ 495 s**, never blended with the 157 s
squash→LANDED leg. The squash is the lander's commit (created at land time,
338 s after the relay), not the work clock; quoting 157 s as this row's
READY→LANDED would understate the bound by 3.2×.

## Wave position — git4 inside the ten-commit chain

Git stamps tier M (this run's replay); hub seconds tier B (brief); lags D.
Squash order and hub-flip order agree at every position this run:

| Pos | Seat | Squash (M, UTC) | Hub LANDED (B, UTC) | squash→LANDED lag (s, D) |
|---|---|---|---|---|
| 1 | git42 | 21:40:11Z | 21:43:03Z | 172 |
| 2 | git27 | 21:40:17Z | 21:43:05Z | 168 |
| 3 | git11 | 21:40:20Z | 21:43:08Z | 168 |
| 4 | git10 | 21:40:24Z | 21:43:10Z | 166 |
| 5 | git20 | 21:40:28Z | 21:43:12Z | 164 |
| 6 | git35 | 21:40:33Z | 21:43:14Z | 161 |
| 7 | git9 | 21:40:38Z | 21:43:16Z | 158 |
| 8 | **git4** | **21:40:42Z** | **21:43:19Z** | **157** |
| 9 | git22 | 21:40:46Z | 21:43:21Z | 155 |
| 10 | git45 | 21:40:53Z | 21:43:23Z | 150 |

git4: 8th squash (`68ff1cb`) and 8th flip; its 157 s lag sits just below the
wave median 162.5 s (range 150–172 s, D from the table above) — a mid-tail
lander leg, not an outlier. READY→LANDED (≤495 s) is the second-smallest
point on the eight-seat relayed ladder (998, 954, 763, 763, 637, 562, **495**,
412 s; sibling replay `studies/git20-wave228-landing-1212.md:242`,
2026-12-12): the ladder falls with arrival order, so git4's short wait is
its late READY (21:35:04Z, latest relayed except git22), not a faster
individual landing.

## First-try or FIX-rounds?

First-try **consistent on named carriers, NIC everywhere else** — no stronger
verdict is honest from this clone:

- Exactly one commit in `--all --grep t_261212184911832c22` (`68ff1cb`,
  measured this run, tier M); the payload path was single-created by it and
  no later commit touches the row id.
- No FIX note, FIX commit or re-READY traces this row in-tree (grep = 0);
  hub FIX notes themselves are NIC (board not in clone).
- The payload's own READY (`698a673`, leg 5) is the only READY stanza the
  file carries; a superseded READY would leave no in-clone trace, so
  "no FIX round hub-side" stays unprovable here and is not claimed.

## Findings

1. **The wait lived before READY, not in the lander.** 95.26 % of
   filed→LANDED (9953 s of 10448 s) elapsed before the fused relay second;
   the lander tail (relay→hub) is 495 s at most, 4.74 % of the total.
2. **git4's legs are mid-wave on every clock:** 8th/10 squash and flip,
   157 s squash→LANDED against a 162.5 s wave median, ≤495 s READY→LANDED
   as the second-smallest relayed point. Nothing about this row's landing
   was exceptional in either direction.
3. **Every hub-note leg except the two brief-relayed seconds is NIC**, and
   the cause is measured in code (`burst/supervisor.py:102-106` drops `at`),
   not guessed. Claim, 404/mirror, separate SEEN/READY seconds, bylines and
   FIX notes must stay named gaps at every wave freeze.
4. **First-try holds only as a bounded negative:** one named commit,
   single-create payload, zero FIX traces in-tree. The deleted burst head
   `698a673` cannot be re-inspected, so a hub-side FIX round is neither
   claimed nor excluded.

## Ranked conclusion (first = do first)

1. **Do first — price the queue leg, not the lander leg.** At each wave
   freeze, print per row: filed stamp (D), relayed SEEN/READY second or
   CENSORED, squash sha + committer (M), hub LANDED (B), then
   READY→LANDED as a bound (point only when the relay names READY),
   READY→squash and squash→LANDED separately, and the arrival-order rank.
   On wave-228 that reads git4 as ≤495 s = 338 s queue + 157 s lander tail,
   and the wave's falling ladder (998→412 s) as an arrival-order effect —
   the lever is earlier readiness, not a faster sweep.
2. **Cut the pre-READY 95 %.** 9953 s elapsed filed→relay for this row; post
   readiness as early as the gate allows (green pytest on the pushed branch,
   then SEEN+READY in the same push) instead of tuning a 157 s tail.
3. **Censor per row, never fill by analogy.** git4 has no claim/404/mirror
   leg to relay; rows that do (git9/git10/git20 origins, git11's re-claim)
   carry their own audits. Never attribute a relayed-subset mean to the
   wave, and never split a fused SEEN+READY second.
4. **Judge first-try on named carriers only** — one `--all --grep` commit,
   single-create path, blob present at HEAD, no FIX trace — and record hub
   FIX verdicts as NIC while the board stays out of the clone.
5. **REJECTED:** quoting 157 s (squash→LANDED) as READY→LANDED; computing
   filed→LANDED cohort means over censored rows; or treating "no FIX trace
   in clone" as proof no FIX round happened hub-side.

First executable step: on the next wave-freeze brief, emit the one-line-per-row
table of item 1 from the brief's own relay lines plus one `git log` replay —
no new module, no new clock.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git4-wave212-landing-1212.md` (subject payload: tier discipline, freeze wording, own CHECK/READY at lines 435-452 naming `698a673`) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git20-wave228-landing-1212.md` (wave-228 sibling audit: ten-commit chain, eight-seat READY ladder with git4 at 495/338/157 s, line 242) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git11-wave228-landing-1212.md` (wave-228 sibling audit: position/lag table, `opencode.json` scope precedent lines 7-11) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git4-wave208-landing-1212.md` (same-seat predecessor audit: two-clock pairing and bounded-negative discipline this cut extends) | 2026-12-12 | tool (within 60d) |
| S5 | `superleader/land_gate.py` (READY/SEEN/FIX proof kinds the chain legs name; last touched `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S6 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode: first 12 digits YYMMDDHHMMSS UTC, the D-tier stamps used above) | 2026-12-10 | tool (within 60d) |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at` — measured cause of the NIC hub-second legs) | 2026-12-12 | tool (within 60d) |
| S8 | This session's git replay, freeze 2026-12-13T00:02:12Z at HEAD `2136e28` (subject `68ff1cb` full sha/stamp/diff, `--all --grep` count = 1, ten-commit chain order, lag/interval arithmetic) | 2026-12-13 | tool, measured (within 60d) |
| S9 | Brief for row `t_261212214629cef61b` (hub tier B: subject done 21:43:19Z, SEEN+READY 21:35:04Z, wave window, probe OPEN=0, scoped landed ≥971 cycle228) | 2026-12-12 | tool, brief-stated (within 60d) |

9 dated sources; all within 60 days of 2026-12-13, so the 2-year method class
is not needed. Hub note seconds beyond the brief relays are NIC wherever
graded above; no number rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave228-landing-1212.md`
  must be ≥ 5 (recorded in the READY block below after writing).
- Scope: `git status --porcelain` shows only this studies file added by this
  row (`M opencode.json` is the pre-existing harness edit, excluded).
- Suite: `python3 -m pytest -q` run this session; last line carried into the
  row's READY/result verbatim.

## FILES

- `studies/git4-wave228-landing-1212.md` (new; this row's only file)

## READY

CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave228-landing-1212.md`
-> `37` (floor >= 5, measured this session by the checker sub-agent).
Suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 113.96s (0:01:53)`, exit 0.

READY burst/t_261212214629cef61b a6eaf3d

(The sha names the parent commit carrying the CHECK output above; this final
commit adds only this READY line — the structural pattern of the subject
payload's own READY at `studies/git4-wave212-landing-1212.md:452`.)
