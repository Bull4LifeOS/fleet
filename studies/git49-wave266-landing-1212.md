# git49 wave266 landing: audited row t_26121304475351c890 filed 04:47:53Z -> worktree 05:03:32Z -> SEEN+READY 05:17:30Z (READY sha n/p) -> squash `75a2a2ed` 06:02:54Z -> done 06:06:59Z — READY->done 2969 s (2724 s to own squash + 245 s squash->done flush), position 18 of 20 in both clocks, squash->done lag draining strictly 525 s -> 225 s (spread 300 s) because squashes span 387 s while `done_at` spans only 87 s

Study date: 2026-12-13
Seat: git49 · Audited row: `t_26121304475351c890` (SL-GOAL fill25 study row,
cycle259 replacements; its payload is `studies/git49-wave259-landing-1212.md`,
landed by squash `75a2a2edc4b78793bb37b1740a38a665a6019f51`) · This (fill20c)
row: `t_2612130614307091a1` · Slug: `git49-wave266-landing-1212` · File:
`studies/git49-wave266-landing-1212.md` · FILES: this one file (new — the only
path this row changes).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured `git status --porcelain` -> ` M opencode.json`, present before
this row's first edit). It is not row work, is left untouched, and is not staged
or committed by this row — the same in-tree precedent this seat recorded for its
last cut (`studies/git49-wave259-landing-1212.md:11-15`).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run: `ls tools/test_study_door.py` -> absent, `tools/study_freshness_check.py`
present — the same absence the predecessor cuts recorded
(`studies/git49-wave259-landing-1212.md:19-25`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of seat git49's own just-landed row
  `t_26121304475351c890` (fill25; payload `studies/git49-wave259-landing-1212.md`):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency (point if the
  brief relays the READY second, else a bound), first-try vs FIX rounds, its
  place in the 06:05-06:07Z sweep wave (20 seats zeroed; leader probes
  06:08:09Z + 06:11:06Z identical OPEN=0), then >= 5 dated sources and a ranked
  fleet lesson (first = do first). Cite row ids + note timestamps; state freeze
  times; never invent numbers. Done-when: stand-down measured; evidence table +
  LANDED sha; one file only in `git status`; READY note with branch/sha + CHECK
  output.
- **BEST:** extend, do not rebuild. The audited row IS this seat's immediate
  predecessor cut `studies/git49-wave259-landing-1212.md`: its tiered evidence
  table, freeze-time block, wave-lag table, scored ranked lessons and CHECK
  conventions are reused, with the comparability/cost/measurability criteria
  carried verbatim so wave-over-wave numbers stay like-for-like. What is new
  here: (1) the squash->done lag band widened from wave259's 212-249 s
  (spread 37 s over a 110 s squash span) to a strictly monotone drain
  525 s -> 225 s (spread 300 s) — the squash span grew to 387 s while the
  `done_at` flush stayed tight at 87 s, so the lag is the difference of two
  batch clocks, not a per-seat queue; (2) one negative cross-clock leg:
  git18's brief READY second (05:58:28Z) falls 90 s *after* its own squash
  (05:56:58Z), breaking any pooled READY->squash mean unless flagged;
  (3) the main cohort (16 seats READY 05:15:02Z-05:17:30Z) is unexpectedly
  tight — READY->done 2969-3045 s (spread 76 s) — while git10's fill23 READY
  (03:10:44Z) lands in the same flush at 10527 s, the wave259 cohort-mixture
  trap in extreme form; (4) the READY-sha regression is unchanged: the brief
  relays sha12 for only 4 of 20 seats and none of the four resolves here.
- **DATA:** measured 2026-12-13 in this clone before this edit, at HEAD
  `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer
  2026-12-13T01:16:26-05:00 = 2026-12-13T06:16:26Z). Git: landing squash `75a2a2ed`
  (author == committer = landing bot, 2026-12-13T01:02:54-05:00 =
  2026-12-13T06:02:54Z; 1 file `studies/git49-wave259-landing-1212.md` +418;
  blob `1f6bb964` == blob at HEAD; `75a2a2ed` ancestor of HEAD exit 0; parent
  `ff141980` = git48's squash, in-wave, position 17). `git log --all --grep`
  on the row id = exactly 1 hit (the squash; no builder commit and no remote
  ref naming the row in this clone). Window replay: the 20 allocated squashes
  span 05:56:58Z-06:03:25Z in the same order as their brief `done_at` values.
  Brief relays (B): SEEN+READY 05:17:30Z; done 06:06:59Z; wave done span
  06:05:43Z-06:07:10Z (20 seats); leader probes 06:08:09Z + 06:11:06Z identical
  OPEN=0; READY remainder pending 30; scoped landed >= 1289 cycle266. Code
  read: `burst/supervisor.py:102,474,537-538`;
  `tests/test_fill23_claim_to_land_1210.py:147`.
- **PLAN:** (1) stand-down probe before the first body line (below); (2) evidence
  table E1-E12 with a provenance tier per cell and n/p named, never filled;
  (3) derived intervals from the two clocks, flagged, cohort-split;
  (4) the 20-seat wave table (M squash clock joined to B `done_at`, lag per
  seat, squash order, cohort per seat, remainder batch named and excluded);
  (5) findings F1-F6; (6) sources S1-S9 with age classes; (7) scored ranked
  lessons; (8) checker sub-agent runs the brief CHECK, the freshness tool and
  the full suite; (9) commit this one file only (never `opencode.json`) and
  carry branch/sha + CHECK output on the READY/RESULT line.
- **DONE-10/10:** this file exists on the branch and no other path changes; the
  stand-down probe is measured and stated at its instant; the evidence table
  carries the audited row id, the LANDED squash `75a2a2ed` and a tier per cell
  with claim/BURST-404/BRIEF-MIRROR instants and the READY sha published as n/p
  (regression vs wave256 named, not papered over); READY->LANDED ships as the
  2969 s hub-clock point decomposed 2724 + 245 with cross-clock legs flagged,
  the git18 negative leg flagged and excluded from pooled legs, and the cohort
  split beside any pooled number; first-try is a weaker bounded negative
  (1 commit names the row, no FIX relayed, builder tip invisible here); the
  wave table carries all 20 allocated seats, the monotone lag drain and its
  two-span cause (387 s squashes vs 87 s flush), and the post-freeze remainder
  (30 READY) excluded by name; >= 5 dated sources (9 carried) inside their age
  classes; the ranked conclusion has a scored winner and a first action; the
  brief CHECK count is recorded verbatim (>= 5) with the freshness exit and
  the suite's last line.

## Stand-down (Done-when 0, measured 2026-12-13T06:20:49Z, before the first body line)

`test -e studies/git49-wave266-landing-1212.md` -> ABSENT;
`git log --all --oneline -- studies/git49-wave266-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave266` -> 0. No row landed this slug first, so nothing
is stood down and this file is written. (Other seats' wave266 studies may land
while this row works; this probe is stated at its instant and is not re-measured
later.)

## Question

Seat git49's row `t_26121304475351c890` — the fill25 payload
`studies/git49-wave259-landing-1212.md` — was flipped done on the hub at
2026-12-13T06:06:59Z inside the burst lander's 06:05-06:07Z sweep wave (20
allocated seats, done_at 06:05:43Z-06:07:10Z). What was its note chain, how long
was READY->LANDED, was it first-try, and what does this wave — measured against
wave259's depth-25 batch (110 s squash span, 212-249 s lag band) — say about
the lander and about how READY->LANDED must be reported when squash cadence
and the done-flush cadence diverge?

Answer the two clocks force. The landing is on `main`, an ancestor of HEAD,
blob-identical at HEAD (F1) — but the builder commit is absent from this clone,
so the READY sha is n/p here (F2). READY->done is the point **2969 s** — the
brief relays the READY second (05:17:30Z) as well as `done_at`, so both ends
are hub-clock; its decomposition 2724 s READY->squash + 245 s squash->done
crosses clocks in both legs and is flagged, never pooled (F3). The main
16-seat cohort READYed inside 148 s (05:15:02Z-05:17:30Z) and flushed inside
87 s, so its READY->done band is 2969-3045 s (spread 76 s) and this row —
latest READY of the cohort — is its minimum (F4). Two seats break any pooled
leg: git10 (fill23, READY 03:10:44Z -> 10527 s) is the wave259 mixture trap
extreme, and git18's READY second sits 90 s after its own squash (F4). The
squash->done lag drains strictly monotonically 525 s -> 225 s in squash order
(= done order, all 20 seats): squashes span 387 s, the flush spans 87 s, so
the band width is the difference of the two spans, not seat effort (F5). The
refill this row belongs to was filed on two identical OPEN=0 probes taken
06:08:09Z + 06:11:06Z, with 30 READY rows still pending at the brief freeze
and therefore excluded (F6).

## Freeze times (stated once, never pooled)

- Brief freeze (tier B): this row's fill20c brief `t_2612130614307091a1` — the
  twenty-seat allocation for the 06:05-06:07Z sweep wave, this seat's
  SEEN+READY 05:17:30Z and done 06:06:59Z, wave span 06:05:43Z-06:07:10Z,
  leader probes 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z identical
  (OPEN=0 for each of the twenty seats), scoped landed >= 1289 cycle266,
  READY remainder pending 30, and the common-audit ask. The brief relays a
  READY sha12 for 4 of 20 seats only (git10 `b099be323ab1`, git34
  `36a103796c1d`, git37 `2bdcc9adc5e1`, git48 `beb3066d4307`); none for this
  seat, and none of the four resolves to a commit object in this clone
  (`rev-parse --verify` -> "Needed a single revision").
- Repo freeze (tier M): this worktree HEAD
  `0a7a21bac05e6c4d5ef35a02127788eea2645d9f`, committer
  2026-12-13T01:16:26-05:00 (= 2026-12-13T06:16:26Z); the audited row's squash
  `75a2a2ed` is an ancestor of HEAD. By this freeze the brief-freeze remainder
  is still pending on the board (30 READY, tier B) — it is named in F6 and
  excluded from every wave266 statistic below.
- Wall-clock freeze (tier M): 2026-12-13T06:20:49Z (`date -u`, read this session
  before the first edit to this file). Note the slug's `1212`: every squash in
  this wave is stamped 2026-12-13 early morning at `-05:00` (= 2026-12-13T05:56Z-
  06:03Z); the hub `done_at` seconds are 2026-12-13 UTC. Clocks are converted
  once here.
- Audited row's own clocks: filed 2026-12-13T04:47:53Z (tier D); worktree created
  2026-12-13T05:03:32Z (tier R via its landed payload,
  `studies/git49-wave259-landing-1212.md:160-162`, reflog epoch 1797138212);
  builder commit n/p in this clone (tier n/p, E9); SEEN+READY 05:17:30Z (tier B);
  squash 06:02:54Z (tier M); LANDED/done 06:06:59Z (tier B).
- This row's own clocks: filed 2026-12-13T06:14:30Z (tier D, row-id digits
  `261213061430`); probes 06:08:09Z + 06:11:06Z (tier B) precede filing by
  381 s / 204 s.

## Provenance key

**M** = git-measured this session (`show`/`log`/`rev-parse`/`merge-base`/blob ids/
`diff`/`for-each-ref`). **R** = reflog-measured (folded under M, named where it
is the only source of an instant). **B** = brief-relayed hub clock (no live board
read is claimed; `.superleader/` is absent in this clone). **D** = row-id decode
(first 12 digits YYMMDDHHMMSS UTC; method validated
`tests/test_fill23_claim_to_land_1210.py:147`). **P** = quoted by a landed payload
itself. **n/p** = not published: searched for, absent, never interpolated.

## Evidence table — audited row t_26121304475351c890 (2026-12-13, UTC)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:47:53Z (row-id digits `261213044753`) | D | the row existed from that instant | when git49 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE notes | instants n/p; template measured: BURST-404 `the brief ... is not readable by this seat (HTTP %s); the row waits ...` (`burst/supervisor.py:474`) | M + n/p | the wait carrier exists and is machine-written; no 404 is relayed for this row in the brief | any of these notes' instants, or that a 404 happened at all |
| E3 | Worktree / branch created | 2026-12-13T05:03:32Z — 939 s after filing (pickup queue), quoted by its own landed payload (`studies/git49-wave259-landing-1212.md:160-162`) | P | dispatch cost for this row | re-live this run: the instant is the payload's reflog quote, and no local or remote ref naming the row survives in this clone (E11) |
| E4 | SEEN note | instant n/p (relayed only fused with READY, 05:17:30Z); template `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`), posted before READY on green | M + n/p | the chain's test carrier exists with pytest tail, agent seconds and model | this row's pytest tail, agent seconds and model — hub-side, and `notes_of` drops the event `at` (`:102`) |
| E5 | READY note | 2026-12-13T05:17:30Z; the brief relays no sha for this seat — it relays sha12 for 4 of 20 seats (git10 `b099be323ab1`, git34 `36a103796c1d`, git37 `2bdcc9adc5e1`, git48 `beb3066d4307`), and none of those 4 resolves to a commit object in this clone (`rev-parse --verify` -> "Needed a single revision"); no remote ref names this row (E11); template `READY <branch> <sha12>` (`:538`) | B + M (absence) | the READY second the lander was handed, and that the sha leg is unrecoverable here — the wave259 regression, unchanged | the hub note's sha12, the builder tip, or that the relayed sha12s of the other 4 seats name commits reachable from this clone |
| E6 | Landed squash | `75a2a2edc4b78793bb37b1740a38a665a6019f51`, author == committer = landing bot, 2026-12-13T01:02:54-05:00 = 06:02:54Z; 1 file `studies/git49-wave259-landing-1212.md` +418; parent `ff141980` (git48's fill10b squash, in-wave, position 17) | M | the row's payload, identity, single file and the lander's own squash clock | the builder's pre-squash branch shape: no builder commit is in this clone (E7/E9) |
| E7 | Squash equivalence | blob `75a2a2ed:studies/git49-wave259-landing-1212.md` == blob at HEAD (`1f6bb964`); `75a2a2ed` ancestor of HEAD exit 0; builder-commit blob: n/p (no builder commit in clone, E5) | M + n/p | the landed bytes survived byte-for-byte from squash to HEAD (06:16:26Z) and nothing was lost after landing | that the squash preserved the builder tip byte-for-byte — wave256 sealed this three-way (builder == squash == HEAD); here only two legs exist |
| E8 | LANDED note / done | sha `75a2a2ed` (E6), at 2026-12-13T06:06:59Z | B (+M sha) | the row left the seat at this instant; 18th of 20 allocated `done_at` values (06:05:43Z-06:07:10Z), 18th squash too — both clocks agree on position for all 20 seats | any hub note second beyond the relayed `done_at` |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (the squash); exactly that 1 touches the payload; no builder commit and no remote ref naming the row in this clone; this brief relays no FIX for it | M + B | a bounded negative for a lead FIX round that left a note or a new commit in git | that the seat needed no fix round before READY: a builder-side fix whose tip never reached this clone would be invisible (weaker than wave256's 2-commit bound) |
| E10 | Batch position | 18th of 20 allocated squashes (05:56:58Z-06:03:25Z, span 387 s, largest inter-squash gap 83 s git37->git45); the window replay holds the 20 allocated squashes interleaved with other waves' landings (fill22c 05:51-05:58Z and 06:11Z bursts, kit commits) — not an allocated-only chain as in wave259 | M + B | the allocated wave landed in slice order on both clocks despite interleaving | lander intent per gap: a gap is cadence or pause, not seat effort |
| E11 | Absences measured this run | READY sha relayed for this seat: none (E5); relayed sha12s resolving in clone: 0 of 4; remote ref naming the row: absent (`rev-parse origin/burst/t_26121304475351c890` exit 128; `origin/burst/*` = 144 refs); `burst_out/` absent; `.superleader/` absent | M | the READY tip survives only as the hub note and the squash in this clone; the git legs beyond the squash are unrecoverable here | the branch tip's bytes before the lander's rewrite beyond the payload blob at HEAD (E7) |
| E12 | Refill leg (this row) | probes 06:08:09Z + 06:11:06Z (B) -> filed 06:14:30Z (D): probe2->filed 204 s; worktree this run after 06:14:30Z | B + D | the fill20c wave was filed on the zero-seat probes and this row's own filing second is measured | the trigger of the probes' OPEN=0 reading |

Note-chain summary: filed 04:47:53Z (E1) -> claim attempt <= 05:03:32Z (instant
n/p, E2) -> [BURST-404 / BRIEF-MIRROR / AGENT-PULSE: n/p, none relayed] -> worktree
05:03:32Z (E3) -> payload written, builder commit instant + sha n/p in this clone
(E5/E9) -> SEEN (n/p, E4) + READY 05:17:30Z, sha n/p (E5) -> squash `75a2a2ed`
06:02:54Z (E6) -> LANDED/done 06:06:59Z (E8). The hub legs (claim, mirror, SEEN
post) are board-side and absent from this clone; the git legs are complete from
the squash onward. Cross-clock legs are flagged where used. Unlike wave256, this
cycle's git legs close NO leg the relay leaves open: the READY tip sha is neither
relayed for this seat nor recoverable from a remote ref, and the 4 sha12s the
brief does relay resolve to nothing here — the relay-shape lesson returns,
unchanged (ranked rule 3).

## Derived intervals (arithmetic on the dated clocks above; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of age | Tier |
|---|---|---:|---:|---|
| pickup: filed -> worktree created | 04:47:53Z -> 05:03:32Z | **939** (15m39s) | 19.8% | D + P |
| work: worktree -> READY | 05:03:32Z -> 05:17:30Z | **838** (13m58s) | 17.7% | P + B |
| READY -> squash | 05:17:30Z -> 06:02:54Z | **2724** | 57.4% | B -> M (cross-clock) |
| squash -> done | 06:02:54Z -> 06:06:59Z | **245** | 5.2% | M -> B (cross-clock) |
| READY -> done (point) | 05:17:30Z -> 06:06:59Z | **2969** (49m29s) | 62.6% | B -> B (hub clock) |
| total: filed -> done | 04:47:53Z -> 06:06:59Z | **4746** (79m06s) | 100% | D + B |

READY->LANDED (E5/E8): the brief relays both seconds on the hub clock, so the
point 2969 s stands without a bound. Its decomposition 2724 + 245 = 2969 s is
stated plainly — both legs cross clocks (hub READY vs `-05:00` squash stamps)
and are never pooled as a third clock. Inside the work leg, no builder-commit
second exists in this clone (E9), so the wave256 split (commit at 540 s, READY
tail 114 s) cannot be repeated; 838 s is the whole worktree->READY leg,
checker/fix/commit tail included. Cohort context (derived below): the main
16-seat cohort's READY->done spans 2969-3045 s (mean 3014.2, median 3018.5)
and this row's 2969 s is the cohort minimum — because it READYed last
(05:17:30Z) into the same 87 s flush, not because its seat was fastest. Two
seats are excluded from every pooled leg and named: git18 (READY->squash
**-90 s**, a negative cross-clock leg, F4) and git10 (READY->done 10527 s,
a different READY cohort, fill23).

## Wave table — the 20 allocated seats: brief `done_at` (B) joined to the git squash clock (M), squash order

| Pos | Seat | Cohort | Squash | Squash UTC | `done_at` (B) | Lag s | READY (B) | READY->done s |
|---|---|---|---|---|---|---:|---|---:|
| 1 | git18 | fill25 | `e9d15123` | 05:56:58Z | 06:05:43Z | 525 | 05:58:28Z | 435 |
| 2 | git34 | fill10b | `15ca4a88` | 05:57:19Z | 06:05:47Z | 508 | 05:15:02Z | 3045 |
| 3 | git44 | fill25 | `d7ce4ad6` | 05:58:04Z | 06:05:55Z | 471 | 05:15:17Z | 3038 |
| 4 | git43 | fill10b | `cfbb4166` | 05:58:24Z | 06:05:58Z | 454 | 05:15:27Z | 3031 |
| 5 | git10 | fill23 | `7820c6b3` | 05:58:56Z | 06:06:11Z | 435 | 03:10:44Z | 10527 |
| 6 | git31 | fill25 | `d2daec81` | 05:59:07Z | 06:06:14Z | 427 | 05:15:51Z | 3023 |
| 7 | git50 | fill7e | `1ac8efcc` | 05:59:17Z | 06:06:17Z | 420 | 05:15:58Z | 3019 |
| 8 | git46 | fill25 | `e9704287` | 05:59:25Z | 06:06:22Z | 417 | 05:15:58Z | 3024 |
| 9 | git36 | fill25 | `1960b86e` | 05:59:30Z | 06:06:25Z | 415 | 05:15:59Z | 3026 |
| 10 | git41 | fill25 | `2d888a60` | 05:59:35Z | 06:06:29Z | 414 | 05:16:05Z | 3024 |
| 11 | git38 | fill25 | `7e40e497` | 05:59:41Z | 06:06:31Z | 410 | 05:16:14Z | 3017 |
| 12 | git39 | fill25 | `09332da8` | 05:59:46Z | 06:06:34Z | 408 | 05:16:16Z | 3018 |
| 13 | git47 | fill25 | `f2b07326` | 05:59:52Z | 06:06:37Z | 405 | 05:16:19Z | 3018 |
| 14 | git40 | fill25 | `953d2ca5` | 06:00:02Z | 06:06:42Z | 400 | 05:16:39Z | 3003 |
| 15 | git37 | fill10b | `2d3061b1` | 06:00:26Z | 06:06:46Z | 380 | 05:16:43Z | 3003 |
| 16 | git45 | fill25 | `d55f286c` | 06:01:49Z | 06:06:50Z | 301 | 05:17:04Z | 2986 |
| 17 | git48 | fill10b | `ff141980` | 06:02:31Z | 06:06:53Z | 262 | 05:17:10Z | 2983 |
| 18 | **git49** | **fill25** | **`75a2a2ed`** | **06:02:54Z** | **06:06:59Z** | **245** | **05:17:30Z** | **2969** |
| 19 | git5 | SL-F | `313392d9` | 06:03:18Z | 06:07:07Z | 229 | n/p | n/p |
| 20 | git4 | SL-E | `4ffc79b2` | 06:03:25Z | 06:07:10Z | 225 | n/p | n/p |

Derived batch paragraph (all arithmetic on B+M instants above; the pending
remainder of F6 is excluded): squash span 05:56:58Z-06:03:25Z = 387 s for 20
squashes (mean gap 20.4 s, largest gap 83 s, git37->git45); `done_at` span
06:05:43Z-06:07:10Z = 87 s; squash order == `done_at` order for all 20 seats
(both clocks monotone together). Lag band (squash->done): min 225, max 525,
spread 300, mean 387.6, median 412 — **strictly decreasing in squash order,
every step** (525, 508, 471, 454, 435, 427, 420, 417, 415, 414, 410, 408, 405,
400, 380, 301, 262, 245, 229, 225; no bump, no plateau). Because the flush
(87 s) is tighter than the squash span (387 s), lag drains almost
second-for-second with squash time: the band is the 387 s squash span minus
the 87 s flush span = 300 s spread, exactly the measured spread. READY->done:
maincohort (16 seats: git31,34,36,37,38,39,40,41,43,44,45,46,47,48,49,50;
READY 05:15:02Z-05:17:30Z, spread 148 s) 2969-3045 s, mean 3014.2, median
3018.5 — non-overlapping with git10 (10527 s, fill23 READY 03:10:44Z) and
incommensurable with git18 (435 s, READY 05:58:28Z relayed 90 s after its
squash). git4/git5 relay no READY second, so no READY leg is quoted for them.

## Findings

**F1 — Identity holds two-way; the third leg is gone.** The squash
`75a2a2edc4b78793bb37b1740a38a665a6019f51` is an ancestor of HEAD, adds exactly
the payload file (+418), and its blob `1f6bb964` is still the blob at HEAD
(E6/E7). Its parent `ff141980` is git48's in-wave squash (position 17), so the
chain is contiguous at this seat. What wave256 sealed three-way (builder
commit blob == squash blob == HEAD blob, diff 0) cannot be sealed here: no
builder commit for the audited row exists in this clone (E5/E9/E11). The row's
landing is proven; the builder tip that the lander rewrote is not reachable
from this clone.

**F2 — First-try is a weaker bounded negative, and the sha leg regressed
again.** Exactly one commit in `--all` names the row (the squash), exactly one
touches the payload, and the brief relays no FIX (E9) — so no FIX round that
left git or hub evidence in this clone's view happened. But wave256's bound
rested on 2 commits (builder + squash) with the builder recovered from a
remote ref; here the builder tip is invisible, so a pre-READY fix round on the
seat would leave no trace this study can see. The relay shape regressed
further: the brief relays a READY sha12 for 4 of 20 seats (git10, git34,
git37, git48) and none of the four resolves to a commit object in this clone
(E5). A sha12 that resolves to nothing and a sha omitted for 16 seats are the
same defect at two strengths.

**F3 — READY->LANDED 2969 s decomposes 2724 + 245; the queue legs dominate
and the seat leg is again the smallest measured leg.** READY->squash 2724 s
(57.4% of the row's 4746 s age) + squash->done flush 245 s (5.2%) (E8, derived
table). Queue legs (pickup 939 s + READY->squash 2724 s = 3663 s, 77.2% of
age) dominate; the work leg is 838 s (17.7%) and, unlike wave256, cannot be
split at the builder commit because that instant is n/p here (E9). On the hub
clock the row waited 2969 s for a 245 s flush leg — the queue is the latency,
again, and this wave it is a 45-minute batch wait, not wave259's 881 s.

**F4 — The main cohort is tight; two named seats break pooling.** 16 seats
READYed inside 148 s (05:15:02Z-05:17:30Z) into one flush, so their
READY->done band is 2969-3045 s (spread 76 s, mean 3014.2, median 3018.5) —
this row, latest READY, is the band minimum at 2969 s for the accidental
reason that it queued least, not that it worked fastest. git10 (fill23, READY
03:10:44Z -> READY->done 10527 s) sat READY ~2h for the same flush: pooling it
lifts the 18-seat mean to 3288.3 s and misranks every main-cohort seat.
git18 is worse: its brief READY second (05:58:28Z) is **90 s after** its own
squash (05:56:58Z), a negative cross-clock leg — either the fused SEEN+READY
relay second is late, or the lander acted on the branch before the READY note
second the brief relays; either way no READY->squash leg for git18 can be
quoted, and its 435 s READY->done must not enter any mean. Exclusion by name,
with instants, is the only honest handling.

**F5 — The lag band is the difference of two batch spans; width is not a
depth law.** Wave266: squashes span 387 s, flush spans 87 s, lag drains
strictly 525 s -> 225 s (spread 300 = 387 - 87, exact). Wave259: squashes
span 110 s, flush span 73 s, lag band 212-249 s (spread 37 = 110 - 73,
exact). Depth 20 vs 25 did not drive either width; squash cadence did. The
closing lags converge to the same neighbourhood (wave266 last seat 225 s,
this seat 245 s; wave259 plateau 212-214 s) because the last squash sits
closest to its flush slot. A lander that squashes 20 rows over 387 s and then
posts `done_at` in 87 s is not lag-limited by depth; the measured "lag" per
seat is mostly its waiting time for the flush, which is earliest for nobody
and latest for the first seat.

**F6 — The refill was filed on two identical zero probes; the 30-row READY
remainder is pending at the brief freeze and excluded, not pooled.** Probes
06:08:09Z + 06:11:06Z (177 s apart) read OPEN=0 for all twenty seats; this
row was filed 06:14:30Z, 204 s after probe 2 (E12). At the brief freeze 30
claimed READY rows (second rows included) were still pending the lander, and
scoped landed stood at >= 1289 cycle266 (60 past wave259's >= 1229 cycle259).
Those 30 are a later batch by their own freeze; pooling them into wave266
would corrupt both spans (387 s / 87 s). Exclusion by freeze, with the counts
named, is what the brief freeze (pending) requires.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20c brief `t_2612130614307091a1`: 20-seat allocation (READY seconds + done_at + cohort tag per seat where relayed), wave span 06:05:43Z-06:07:10Z, probes 06:08:09Z + 06:11:06Z OPEN=0, remainder 30 READY pending, landed >= 1289 cycle266 | 2026-12-13 | data (0d) | E2,E5,E8,E12; wave table B clock; freeze B |
| S2 | Landing squash `75a2a2edc4b78793bb37b1740a38a665a6019f51` (`show`/`stat`/blob/parent/`merge-base` this run): 1 file +418, committer 2026-12-13T01:02:54-05:00 = 2026-12-13T06:02:54Z | 2026-12-13 | data (0d) | E6,E7,E8; batch position |
| S3 | Window replay this run (`git log --all` 05:56:58Z-06:03:25Z = the 20 allocated squashes in done order, interleaved with fill22c/kit landings) + HEAD `0a7a21ba` 2026-12-13T06:16:26Z | 2026-12-13 | data (0d) | E10,E11; wave table M clock; F5 |
| S4 | Audited row's landed payload `studies/git49-wave259-landing-1212.md` (blob `1f6bb964` at squash and HEAD; its freeze quotes this row's filing/worktree clocks at `:160-162`) | 2026-12-13 | data (0d) | E1,E3; audited-row clocks |
| S5 | Predecessor study `studies/git49-wave256-landing-1212.md` (squash `5b6183cabcf2f5d238950c898cc92e11c99cd989`, 2026-12-13T04:27:11Z) via S4's series | 2026-12-13 | data (0d) | F5 wave259/wave256 band comparison |
| S6 | `burst/supervisor.py:102,474,537-538` (last commit 2026-12-12T13:03:39-05:00): `notes_of` drops event `at`; BURST-404 wait note; SEEN and READY templates | 2026-12-12 | method (1d, 2y class) | E2,E4,E5 templates |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11T00:41:34-05:00): row-id filing decode, validated 2026-12-10 | 2026-12-11 | method (2d, 2y class) | E1,E12 tier D |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10T14:27:49-05:00) | 2026-12-10 | tool (3d, 60d class) | CHECK freshness run |
| S9 | Absence + refill measurements this run (`for-each-ref` 144 remote refs, `rev-parse` exit 128, `ls -d burst_out .superleader` absent, wall freeze 2026-12-13T06:20:49Z) | 2026-12-13 | data (0d) | E5,E9,E11,E12 |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven arithmetic (interval
subtractions, cohort means/medians, the 387 - 87 = 300 span identity, lag-band
statistics) is flagged in place and excluded from the tally. No instant above
is invented: every second is M, R, B, D or P tier as labelled, and n/p cells
are named, never interpolated.

## Ranked fleet lessons (scored; winner first = do first)

Criteria (carried verbatim from wave256 for like-for-like scoring):
comparability 0.40, cost/risk 0.30, measurability 0.30. Scores 1-5.

| Rank | Lesson | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 | **Report READY->LANDED per READY cohort and flag negative cross-clock legs by name; never pool a cohort outlier or a -90 s leg into a mean — relay batch-start (first squash second) and flush span beside READY/done in every fill brief. (WINNER)** Measured: main-cohort band 2969-3045 s (spread 76 s) vs git10 10527 s filling the same flush and git18 READY->squash -90 s (F4, wave table). | 5 | 5 | 5 | **5.00** |
| 2 | **Judge a lander wave by its two spans (squash span, done-flush span) and their difference, not by lag spread or depth alone.** Measured: wave266 spread 300 = 387 - 87 exactly; wave259 spread 37 = 110 - 73 exactly (F5). | 4 | 5 | 5 | 4.60 |
| 3 | **Relay a resolvable READY sha for every seat (full builder sha, verified against the clone), or keep the builder ref.** Measured: 16 of 20 seats relay none; the 4 relayed sha12s resolve to no commit here; audited row's builder tip is unreachable and blob equality degraded three-way -> two-way (E5/E7/E11, F1/F2). | 4 | 4 | 5 | 4.30 |
| 4 | **When 30 READY rows are pending at the brief freeze, name that remainder as its own later batch — never pool it into the wave that just flushed.** Measured: remainder 30 READY pending, landed >= 1289 cycle266 at the fill20c freeze (F6, S1). | 5 | 3 | 4 | 4.10 |
| 5 | **REJECTED: pool all seats' READY->done into one mean/median and rank seats by it.** Measured: the pooled 18-seat mean 3288.3 s is lifted ~274 s by git10 alone and would rank this seat (2969 s, cohort minimum for READYing last) "fastest" for an accidental queue reason (F4). (REJECTED) | 1 | 5 | 1 | 2.20 |

**Winner: rule 1 (5.00).** DO THIS FIRST: in the next fill brief, relay per-seat
cohort + first-squash second + flush span beside SEEN+READY and `done_at`, and
publish READY->done split at the largest READY gap in the wave — flagging any
negative READY->squash leg (here git18 -90 s) as a relay defect, not a seat
time. Cost is fields the lander already knows; it removes the one number in
this wave that currently misranks seats by construction.

## Risks / what would refute this study

- If the audited row's builder commit surfaces later (a remote ref fetched after
  this repo freeze), E5/E9 become `n/p` -> measured and the F2 bound strengthens
  or breaks: a builder timestamp after 05:17:30Z would refute the READY second,
  and a second builder commit would refute first-try. The 2969 s hub point and
  the cohort split (F3/F4) stand either way — they use no gitbuilder leg.
- If a relayed `done_at` or SEEN+READY second in the brief is mis-copied, the
  affected seat's lag and READY->done shift by the error. The perfect
  squash-order == `done_at`-order agreement across all 20 seats cross-validates
  the relay's ordinals, not its seconds; a uniform shift would move every lag
  together and leave the spans (387 s / 87 s) and the drain shape intact.
- The fused SEEN+READY relay publishes one second for two notes (E4), and
  git18's -90 s leg shows that second can disagree with the squash clock
  entirely. If other seats' fused seconds are similarly late by minutes, every
  READY->squash leg here is an upper bound by that gap; the hub-clock points
  (READY->done per seat) and the 387 - 87 = 300 identity are unaffected.
- Cross-clock legs (2724 s, 245 s) trust the squashes' `-05:00` committer
  stamps. A skewed lander clock would move batch legs together; the hub-clock
  point (2969 s) and both cohort bands are clock-pure and stand.
- Stand-down loser: if another row lands `studies/git49-wave266-landing-1212.md`
  after this row's probe (2026-12-13T06:20:49Z) but before this branch lands,
  this file loses by Done-when 0 and the seat's study is the other row's — this
  study's wave numbers remain quotable, its slug does not survive.

## CHECK (measured 2026-12-13 by the checker sub-agent, this run)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave266-landing-1212.md`
  -> **36** (>= 5 required), exit 0. (Checker measured 35 before this section
  was filled; recount after filling: 36.)
- Freshness `python3 tools/study_freshness_check.py --today 2026-12-13 studies/git49-wave266-landing-1212.md`
  -> exit 0: `studies/git49-wave266-landing-1212.md: dated=19 oldest=2026-12-10 reference=2026-12-13`.
- Full suite `python3 -m pytest -q` -> exit 0:
  `5093 passed, 4 skipped, 312 xfailed in 97.13s (0:01:37)`.
- `git status --porcelain` -> only this studies file added (plus the pre-existing
  unstaged `opencode.json` harness edit in the Scope note, not staged by this row).
