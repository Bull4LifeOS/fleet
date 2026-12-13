# Wave-228 landing 21:43:03Z–21:43:23Z: seat git22's fill19 row `t_261212193010330133` flipped done 21:43:21Z (9th of 10 on both clocks) with a fused SEEN+READY relay at 21:36:29Z — READY→LANDED ≤412 s (412 s as the READY-named point, 257 s of it before the squash), squash→LANDED 155 s, smallest relayed READY→LANDED point in the wave because its READY was the latest relayed, first-try consistent on named carriers with a disclosed self-amendment tail

Slug: `studies/git22-wave228-landing-1212.md` · Date: 2026-12-12 · Seat: git22
This row: `t_2612122146370a83b4` (SL-GOAL fill10, cycle228 replacement for seat
git22; row-id digits decode to filed 2026-12-12T21:46:37Z, tier D). Subject
row: `t_261212193010330133` (seat git22, SL-GOAL study
`git22-wave216-landing-1212` [fill19]), hub done 2026-12-12T21:43:21Z (this
row's brief), landed squash
`c55022ca487a517abe9fc5d16ed5fa8e11721567` (git committer
2026-12-12T16:40:46-05:00 = 21:40:46Z, tier M), parent
`68ff1cb73988faec7fdaaefb304ef93ff36ba96b` (git4's wave-228 squash), carrying
the payload `studies/git22-wave216-landing-1212.md` (1 file, +363 lines,
single create).

FILES: `studies/git22-wave228-landing-1212.md` (new; the only file this row adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (present before this row's first edit, measured 2026-12-13:
1-line model/config block, key stays an `{env:…}` indirection). It is not
this row's work and is never committed by it — in-tree precedent
`studies/git4-wave228-landing-1212.md:15-20` (2026-12-12) and
`studies/git22-wave216-landing-1212.md:321-323` (2026-12-12).

Stand-down check (Done-when 0, measured 2026-12-13 this run):
`ls studies/git22-wave228-landing-1212.md` → no such file; the wave228
studies in-tree are the eight siblings git4/git9/git10/git11/git20/git35/
git42/git45, none for git22. No sibling landed this slug first, so this
study proceeds.

## STUDY note (5 parts, before any edit, per FIRST-GO)

`tools/test_study_door.py` is absent in this checkout (measured 2026-12-13:
`ls` fatal on that path; `tools/study_freshness_check.py` only), and the
board is not in this clone (`.gitignore:8` excludes `.superleader/`), so
this 5-part note ships inside the row's only file, as in the subject payload
`studies/git22-wave216-landing-1212.md:10-62` (2026-12-12).

- **ASKS:** Audit seat git22's just-landed row `t_261212193010330133` (done
  2026-12-12T21:43:21Z, SEEN+READY 2026-12-12T21:36:29Z per the brief) as
  fill10's study for the seat zeroed by the 2026-12-12T21:43:03Z–21:43:23Z
  ten-row landing wave (leader probe 2026-12-12T21:44:02Z: OPEN=0 each).
  Chain: claim/BURST-404 → BRIEF-MIRROR → SEEN pytest line → READY at/by/sha →
  LANDED note sha/at; READY→LANDED latency; first-try or FIX-rounds; ≥5 dated
  sources; ranked conclusion (first = do first). Cite row ids + timestamps;
  state freeze times; never invent numbers.
- **BEST:** Extend this seat's own tier discipline (M/R/B/D/P/NIC) and
  two-clock pairing from the subject payload
  `studies/git22-wave216-landing-1212.md` (2026-12-12 — the very file the
  subject row landed) and the wave-228 sibling audits
  `studies/git4-wave228-landing-1212.md` (2026-12-12) and
  `studies/git45-wave228-landing-1212.md` (2026-12-12). Build nothing new
  (K12): the only new evidence this cut adds is git22's own legs read off
  clocks already replayed there — the 2026-12-12T20:46:26Z pickup the
  payload itself captured (tier P/R), position 9 of 10, and the smallest
  relayed READY→LANDED point (412 s) explained by arrival order.
- **DATA:** Row-id filing decode (D, `t_261212193010330133` →
  2026-12-12T19:30:10Z); brief-relayed fused SEEN+READY and hub-done seconds
  (B); payload's own pickup reflog read, CHECK output and READY stanza
  (P/M-text, in the landed file); git replay of the ten-commit wave-228
  squash chain and subject `c55022c` (M, this run); `burst/supervisor.py:102-106`
  code for why hub note seconds are not in this clone (M). Claim second,
  BURST-404/BRIEF-MIRROR seconds and separate SEEN/READY seconds for this
  row: absent from brief allocation and from every in-tree hit — graded NIC,
  never filled.
- **PLAN:** (1) Evidence table, one row per chain leg, graded per leg.
  (2) Derived intervals, disjoint legs only, shares of filed→LANDED.
  (3) Wave position: git22's latencies against the ten-commit chain.
  (4) First-try verdict on named carriers only, self-amendment tail named.
  (5) ≥5 dated sources, ranked conclusion, CHECK, suite run.
- **DONE-10/10:** Evidence table with timestamps + LANDED sha; READY→LANDED
  latency with its bound; first-try/FIX graded, not asserted; ≥5 dated
  sources; ranked conclusion (first = do first); `git status` shows only
  this studies file added by this row; CHECK grep count ≥5 recorded;
  full `python3 -m pytest -q` green with its last line carried verbatim.

## Question

What does in-repo evidence prove about seat git22's fill19 row
`t_261212193010330133` — its note chain, its READY→LANDED wait inside the
wave-228 landing, and whether it landed first-try — and what is the ranked
fleet lesson (first = do first)?

## Freeze times, each named on the line that uses it, never smoothed

- Wave-228 hub window: ten done seconds 2026-12-12T21:43:03Z–21:43:23Z
  (tier B, this row's brief); leader probe 2026-12-12T21:44:02Z, OPEN=0 for
  each of the ten seats (tier B, context only, never an interval input);
  scoped landed ≥971 (cycle228, tier B, context only).
- Git clocks this run (tier M, committer stamps converted from the `-05:00`
  offset; a naive `…Z` rendering of the local clock is a false suffix):
  wave-228 squash run `c8da6f9` (2026-12-12T21:40:11Z)..`c059b23`
  (2026-12-12T21:40:53Z), 10 contiguous commits; subject squash `c55022c`
  at 2026-12-12T21:40:46Z.
- Repo freeze in this worktree: HEAD
  `515968e353b54325358e1757e39c21c7df61283f` (short `515968e`), committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z (tier M).
- Wall-clock freeze of this study: 2026-12-13T01:18:05Z (`date -u`, measured
  this session, tier M).
- The board is not in this clone (`.gitignore:8` excludes `.superleader/`), so
  no hub note second is recomputed here and none is invented.

## Evidence boundary

- **M (measured in git/code this run):** squash shas, committer stamps, diff
  shapes, blob identity, the one-commit `--all --grep` count for the subject
  row id, the ten-commit wave chain order/stamps, absence of the subject
  branch and builder tip, `burst/supervisor.py:102-106` (`notes_of` drops
  the event `at` — the code-level cause of every NIC hub-second leg below).
- **R/P (reflog/payload-quoted):** the subject row's branch creation
  2026-12-12T20:46:26Z from origin/main at `6f0e39b`, captured in the landed
  payload (`studies/git22-wave216-landing-1212.md:46-47`, 2026-12-12) from
  its own reflog read; the payload's CHECK/READY stanza (same file,
  `:339-363`). These survive only because the payload captured them at its
  freeze — the underlying refs are gone now (leg 5).
- **B (brief-relayed hub tier):** fused SEEN+READY second 21:36:29Z, hub done
  21:43:21Z, wave window and probe. Brief tier is the only source for hub
  seconds; a fused second is never split.
- **D (decoded/derived):** filing stamps from row-id digits
  (`t_261212193010330133` → 2026-12-12T19:30:10Z; decode validated in
  `tests/test_fill23_claim_to_land_1210.py:147`, 2026-12-10); all interval
  arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, any BURST-404 / BRIEF-MIRROR second
  for this row, the separate SEEN and READY seconds, READY byline, hub FIX
  notes, LANDED note text. The brief allocates git22 no 404 leg (its
  404-origin seats are git9/git10/git20; git11's re-claim leg is its own
  audit), and repo-wide grep ties this row id to no BURST/BRIEF-MIRROR term
  dated to its chain — the payload's S1 relay of "BURST mirror-404
  claimed-stuck (mirrors arriving)" (`studies/git22-wave216-landing-1212.md:254`,
  2026-12-12) is batch context, not a leg of this row.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filed | 2026-12-12T19:30:10Z (`t_261212193010330133` digits) | D | Row existed from 19:30:10Z; start of the filed→LANDED clock | Who claimed it, or when |
| 2 | Pickup (branch creation) | 2026-12-12T20:46:26Z, from origin/main at tip `6f0e39b` (committer 20:40:25Z) | P/R | Seat reached the work 4576 s after filing; the single largest named leg | The claim-note second (earlier than pickup by construction, unmeasured) |
| 3 | Claim note | — | NIC | Nothing; no relay, no in-clone note | Any claim latency |
| 4 | BURST-404 → BRIEF-MIRROR | — (no leg allocated to git22; 0 in-tree hits tie the row id to either term as its own leg) | NIC | The 404/mirror path did not open this row's chain as relayed | That no 404 ever occurred hub-side |
| 5 | SEEN (pytest green line) | fused with #6 at 2026-12-12T21:36:29Z; content = payload CHECK block (`studies/git22-wave216-landing-1212.md:339-355`, 2026-12-12) | B + M-text | A green/SEEN instant exists at or before the fused relay second; its recorded tail is `5093 passed, 4 skipped, 312 xfailed in 70.68s` | The separate SEEN second or its hub note text |
| 6 | READY at/by/sha | relay second 21:36:29Z (B); content `READY burst/t_261212193010330133` + builder sha `b176cd6` at `studies/git22-wave216-landing-1212.md:359-363` (M-text); byline NIC; `b176cd6` unresolvable this run (`git cat-file` fatal) and branch `burst/t_261212193010330133` absent (`git branch -a` = 0 lines) | B/M | The row declared READY naming its branch and first-commit sha; the readiness half's refs have since expired, exactly as the payload's F1 predicted | The separate READY second/byline; any builder commit second or diff |
| 7 | LANDED squash | `c55022ca487a517abe9fc5d16ed5fa8e11721567`, committer 2026-12-12T21:40:46Z, parent git4's `68ff1cb`, 1 file +363, single create; blob `6249d0bcf5394a7588147126b66da7a5453989ed` == HEAD blob, diff to HEAD 0 lines, ancestor of HEAD | M | Lander's mainline commit exists, carries exactly the payload file byte-identical at this freeze | The hub flip instant (leg 8) |
| 8 | LANDED hub flip | 2026-12-12T21:43:21Z | B | Row flipped done; 9th of the ten wave flips | The LANDED note's text/byline |

## Derived intervals (D on B+M+R legs above) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed→LANDED |
|---|---|---|
| Filed (D) → pickup branch creation (P/R) | 4576 s (1 h 16 m 16 s) | 57.26 % |
| Pickup (P/R) → fused SEEN/READY relay (B) | 3003 s (50 m 03 s) | 37.58 % |
| Relay second (B) → squash (M) | 257 s (4 m 17 s) | 3.22 % |
| Squash (M) → hub LANDED (B) | 155 s (2 m 35 s) | 1.94 % |
| Filed → LANDED (total) | 7991 s (2 h 13 m 11 s) | 100 % |

READY→LANDED latency, honestly graded: the relay second is fused SEEN+READY,
so the point value **412 s (6 m 52 s)** holds only if the relay names the
READY second; if it names the SEEN second the true wait is strictly smaller.
Bound: **0 s < READY→LANDED ≤ 412 s**, never blended with the 155 s
squash→LANDED leg. The squash is the lander's commit (created at land time,
257 s after the relay), not the work clock; quoting 155 s as this row's
READY→LANDED would understate the bound by 2.7×.

## Wave position — git22 inside the ten-commit chain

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
| 8 | git4 | 21:40:42Z | 21:43:19Z | 157 |
| 9 | **git22** | **21:40:46Z** | **21:43:21Z** | **155** |
| 10 | git45 | 21:40:53Z | 21:43:23Z | 150 |

git22: 9th squash (`c55022c`) and 9th flip; its 155 s lag sits just below
the wave median 162.5 s (range 150–172 s, D from the table above) — a
late-tail lander leg, not an outlier. READY→LANDED (≤412 s) is the smallest
point on the eight-seat relayed ladder (998, 954, 763, 763, 637, 562, 495,
**412 s**; sibling replay `studies/git4-wave228-landing-1212.md:159-164`,
2026-12-12): the ladder falls with arrival order, so git22's short wait is
its late READY (21:36:29Z, the latest relayed second in the wave), not a
faster individual landing. Its squash→LANDED lag falls monotonically with
position across the whole chain (172→150 s), the lander-cadence signature
every sibling table shows.

## First-try or FIX-rounds?

First-try **consistent on named carriers, NIC everywhere else, with a
disclosed self-amendment tail** — no stronger verdict is honest from this
clone:

- Exactly one commit in `--all --grep t_261212193010330133` (`c55022c`,
  measured this run, tier M); the payload path was single-created by it and
  no later commit touches the row id.
- No FIX note, FIX commit or re-READY traces this row in-tree; hub FIX
  notes themselves are NIC (board not in clone).
- The payload discloses its own tail: a checker sub-agent found three
  numeric mismatches (a mis-transcribed sha time, a 165 s vs 284 s gap, a
  78 s vs ~1 s filing span), fixed by follow-up commits on the same branch
  (`studies/git22-wave216-landing-1212.md:226-232`, 2026-12-12) — visible
  self-amendments, not lead send-backs. The gate saw at least two commits on
  one branch and no FIX; a superseded or board-side FIX round would leave
  no in-clone trace, so "no FIX round hub-side" stays unprovable here and
  is not claimed.

## Findings

1. **The wait lived before READY, and its largest named leg is pickup.**
   94.84 % of filed→LANDED (7579 s of 7991 s) elapsed before the fused relay
   second; inside that, filed→pickup alone is 4576 s (57.26 %) — measured
   only because the payload captured its reflog at its own freeze
   (`studies/git22-wave216-landing-1212.md:46-47`). The lander tail
   (relay→hub) is 412 s at most, 5.16 % of the total.
2. **git22's legs are late-wave on every clock:** latest relayed READY
   (21:36:29Z), 9th/10 squash and flip, 155 s squash→LANDED against a
   162.5 s wave median, ≤412 s READY→LANDED as the smallest relayed point.
   The falling ladder (998→412 s) is an arrival-order effect: the last
   ready row waits least because the sweep is already running.
3. **The readiness half expired on schedule — and this cut is the proof.**
   The payload's F1/F3 measured origin branch shelf-life in hours
   (`studies/git22-wave216-landing-1212.md:183-210`, 2026-12-12); at this
   freeze its own builder tip `b176cd6` is not an object and its branch
   resolves nowhere. Every leg beyond the payload text (claim second,
   separate SEEN/READY seconds, bylines, FIX notes) is NIC, and the cause
   is measured in code (`burst/supervisor.py:102-106` drops `at`), not
   guessed.
4. **First-try holds only as a bounded negative with a named tail:** one
   named commit, single-create payload byte-identical at HEAD, zero FIX
   traces in-tree — and three checker-found mismatches self-amended on the
   branch before READY. "Pure first-try, nothing changed after first green"
   would be false on the payload's own evidence; "no lead FIX round" is
   the strongest claim the carriers support, and hub-side it stays NIC.

## Ranked conclusion (first = do first)

1. **Do first — capture the readiness half at freeze, before the refs
   expire.** This row's pickup leg (4576 s, 57.26 %) is known only because
   the subject payload pasted its reflog, HEAD and branch reads at its
   freeze; one wave later its builder tip and branch are gone (finding 3).
   First executable step: at every landing freeze, before any other work,
   record `git reflog show --date=iso-strict <row branch>` (or its absence),
   `git rev-parse <row branch>`/`<squash>:<file>`, and any sha a payload
   names — three commands, no new tool, no board token. Capture is the
   only form of retention this fleet has demonstrated.
2. **Price the queue and pickup legs, not the lander leg.** At each wave
   freeze, print per row: filed stamp (D), pickup instant or CENSORED (R),
   relayed SEEN/READY second or CENSORED (B), squash sha + committer (M),
   hub LANDED (B), then READY→LANDED as a bound (point only when the relay
   names READY), READY→squash and squash→LANDED separately, and the
   arrival-order rank. On wave-228 that reads git22 as ≤412 s = 257 s queue
   + 155 s lander tail, with 94.84 % of the row's age before the relay —
   the lever is earlier pickup/readiness, not a faster sweep.
3. **Cut the pickup leg (57.26 % here; 90 s on a same-batch sibling per
   `studies/git22-wave216-landing-1212.md:238-239`, 2026-12-12).** Publish
   per-row filed→pickup lag in the wave report beside the flip table; its
   cause is hub-side (NIC) and belongs to burst cadence, not seat blame.
   No tuning of a 155 s tail moves a 7991 s row.
4. **Censor per row, never fill by analogy.** git22 has no claim/404/mirror
   leg to relay; rows that do (git9/git10/git20 origins, git11's re-claim)
   carry their own audits. Never split a fused SEEN+READY second, and never
   attribute a relayed-subset mean to the wave.
5. **REJECTED:** quoting 155 s (squash→LANDED) as READY→LANDED; calling the
   landing pure first-try against the payload's disclosed self-amendments;
   or treating "no FIX trace in clone" as proof no FIX round happened
   hub-side.

First executable step: item 1's three freeze commands, pasted verbatim
into the next wave's per-seat study — the subject payload already proved
the form works (`studies/git22-wave216-landing-1212.md:287-295`,
2026-12-12); this cut only re-measures that skipping it costs the leg.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git22-wave216-landing-1212.md` (subject payload: pickup reflog read at lines 46-47, CHECK output at 339-355, READY stanza naming `b176cd6` at 359-363, shelf-life findings F1-F3 at 183-210, self-amendment tail F6 at 226-232) | 2026-12-12 | tool (within 60d) |
| S2 | Brief for row `t_2612122146370a83b4` (hub tier B: subject done 21:43:21Z, SEEN+READY 21:36:29Z, wave window 21:43:03Z–21:43:23Z, probe OPEN=0, scoped landed ≥971 cycle228, 404-origin seat allocation) | 2026-12-12 | tool, brief-stated (within 60d) |
| S3 | `studies/git4-wave228-landing-1212.md` (wave-228 sibling audit: ten-commit chain table, eight-seat READY ladder with git22 at 412/257/155 s, `opencode.json` scope precedent lines 15-20) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git45-wave228-landing-1212.md` (wave-228 sibling audit: two-clock squash/flip separation, `c55022c` named as git22's squash at line 46) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git22-wave204b-landing-1212.md` (same-seat predecessor audit: tier discipline and bounded-negative form this cut extends) | 2026-12-12 | tool (within 60d) |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147` (row-id filing decode: first 12 digits YYMMDDHHMMSS UTC, the D-tier stamps used above) | 2026-12-10 | tool (within 60d) |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at` — measured cause of the NIC hub-second legs; read this run) | 2026-12-13 | tool (within 60d) |
| S8 | `superleader/land_gate.py` (READY/SEEN/FIX proof kinds the chain legs name) | 2026-12-09 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds; absent `tools/test_study_door.py` measured against it) | 2026-12-12 | tool (within 60d) |
| S10 | This session's git replay, freeze 2026-12-13T01:18:05Z at HEAD `515968e` (subject `c55022c` full sha/stamp/parent/diff, blob identity `6249d0b`, `--all --grep` count = 1, ten-commit chain order, `b176cd6` cat-file fatal, branch absence, lag/interval arithmetic) | 2026-12-13 | tool, measured (within 60d) |

10 dated sources; all within 60 days of 2026-12-13, so the 2-year method
class is not needed. Hub note seconds beyond the brief relays are NIC
wherever graded above; no number rests on an invented timestamp.

## Risks

- Hub instants (the relayed SEEN+READY second, `done_at`, the probe, the
  scoped-landed count) are brief-relayed, not read from a live board this run.
- The pickup instant is P/R-tier: captured by the subject payload from its
  own reflog and quoted here; the claim-note second before it remains NIC.
- Filing instants rest on the row-id decode (S6); every D-tier leg inherits
  that proxy.
- First-try is bounded to clone + brief + payload carriers; a board-side
  FIX note with no git trace would not appear.
- The pre-existing harness edit to `opencode.json` is not this row's work
  and is left unstaged; only this studies file is committed.
- Dated-source and count claims inside quoted siblings (S1, S3, S4) are
  P-tier: they inherit those files' own sessions, not this one.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave228-landing-1212.md`
  must be ≥ 5 (recorded in the CHECK output block below after writing).
- Scope: `git status --porcelain` shows only this studies file added by this
  row (`M opencode.json` is the pre-existing harness edit, excluded).
- Suite: `python3 -m pytest -q` run this session; last line carried into the
  row's READY/result verbatim.

## FILES

- `studies/git22-wave228-landing-1212.md` (new; this row's only file)

## CHECK output (measured this run by the checker sub-agent, verbatim)

- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave228-landing-1212.md`
  -> exit 0: `studies/git22-wave228-landing-1212.md: dated=12 oldest=2026-12-09 reference=2026-12-13`
- Suite: `python3 -m pytest -q` -> exit 0, last line verbatim:
  `5093 passed, 4 skipped, 312 xfailed in 129.73s (0:02:09)`
- Status: `git status --porcelain` showed only `?? studies/git22-wave228-landing-1212.md`
  added by this row, plus the pre-existing ` M opencode.json` harness edit,
  excluded per the scope note above.
- Brief CHECK count recorded in the READY line below (floor >= 5).

## READY

CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave228-landing-1212.md`
-> `52` (floor >= 5, measured this run; the checker sub-agent measured the
pre-CHECK-output file at 51, this block adds one date-bearing line).

READY burst/t_2612122146370a83b4 f442c8c
