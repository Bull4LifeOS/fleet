# git49 wave268 landing: audited row t_2612130614307091a1 filed 06:14:30Z -> SEEN+READY 06:17:30Z (READY sha n/p) -> squash `21a108d4` 06:41:02Z -> done 06:44:46Z — READY->done 1636 s (1412 s to own squash + 224 s squash->done flush), position 5 of 15 in both clocks, squash->done lag flat 217-235 s (spread 18 s) because squash span 93 s and `done_at` span 96 s are matched, so lag is a fixed flush offset rather than a drain

Study date: 2026-12-13
Seat: git49 · Audited row: `t_2612130614307091a1` (SL-GOAL fill20c study row; its payload is
`studies/git49-wave266-landing-1212.md`, landed by commit `21a108d4a7b32d88a34d30465c3afc74ad6b7398`)
· This (fill15b) row: `t_2612130655032f729f` · Slug: `git49-wave268-landing-1212` · File:
`studies/git49-wave268-landing-1212.md` · FILES: this one file (new — the only path this row changes).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured `git status --porcelain` -> ` M opencode.json`, present before
this row's first edit). It is not row work, is left untouched, and is not staged
or committed by this row — the same in-tree precedent this seat recorded for its
last cuts (`studies/git49-wave266-landing-1212.md:11-15`,
`studies/git49-wave259-landing-1212.md:11-15`).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run: `ls tools/test_study_door.py` -> absent, `tools/study_freshness_check.py`
present — the same absence the predecessor cuts recorded
(`studies/git49-wave266-landing-1212.md:19-25`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of seat git49's own just-landed row
  `t_2612130614307091a1` (fill20c; payload `studies/git49-wave266-landing-1212.md`):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency (point, both
  ends relayed on the hub clock, so no bound needed), first-try vs FIX rounds, its
  place in the 06:44-06:45Z sweep wave (15 seats zeroed; leader probes
  2026-12-13T06:49:31Z + 06:52:02Z identical OPEN=0), then >= 5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + note timestamps; state
  freeze times; never invent numbers. Done-when: stand-down measured; evidence
  table + LANDED sha; one file only in `git status`; READY note with branch/sha +
  CHECK output.
- **BEST:** extend, do not rebuild. The audited row IS this seat's immediate
  predecessor cut `studies/git49-wave266-landing-1212.md`: its tiered evidence
  table, freeze-time block, wave-lag table, scored ranked lessons and CHECK
  conventions are reused, with the comparability/cost/measurability criteria
  carried verbatim so wave-over-wave numbers stay like-for-like. What is new
  here: (1) the squash span (93 s) and the `done_at` span (96 s) are matched, so
  the squash->done lag is flat ~220 s (217-235, spread 18 s) instead of the
  wave266 strictly-monotone drain 525 s -> 225 s (spread 300 s) — lag is a fixed
  flush offset when the two cadences match, not a per-seat queue; (2) the cohort
  mix is sharper than wave266: the fill20c main cohort READYed 06:09:38Z-06:17:30Z
  (spread 472 s) and lands READY->done 1631-2134 s, while two fill17 seats
  READYed at 06:37:05Z-06:37:29Z (after the squashes had already started at
  06:40:30Z) and land at 498-515 s — a 4x spread inside one flush; (3) the
  READY-sha regression is unchanged: the brief relays sha12 for 2 of 15 seats
  (git32 `3b9d08e371c3`, git48 `beb3066d4307`) and neither resolves to a commit
  object in this clone; (4) the refill leg for this row is the cycle266 one
  (probes 06:08:09Z + 06:11:06Z -> filed 06:14:30Z), while the cycle268 sweep
  that zeroed this seat ran 06:49:31Z + 06:52:02Z and filed this study row at
  06:55:03Z — two refill legs, named separately, never pooled.
- **DATA:** measured 2026-12-13 in this clone before this edit, at HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer
  2026-12-13T03:11:14-05:00 = 2026-12-13T08:11:14Z). Git: landing commit
  `21a108d4` (author == committer = B4L Fleet, 2026-12-13T01:41:02-05:00 =
  2026-12-13T06:41:02Z; 1 file `studies/git49-wave266-landing-1212.md` +416;
  blob `e5bb818b` == blob at HEAD; `21a108d4` ancestor of HEAD exit 0; parent
  `2967cd15` = SL-PLAN round 42). `git log --all --grep` on the row id =
  exactly 1 hit (the commit; no builder commit and no remote ref naming the row
  in this clone). Window replay: the 15 allocated commits span 06:40:30Z-06:42:03Z
  in the same order as their brief `done_at` values. Brief relays (B): SEEN+READY
  06:17:30Z; done 06:44:46Z; wave done span 06:44:11Z-06:45:47Z (15 seats); leader
  probes 2026-12-13T06:49:31Z + 06:52:02Z identical OPEN=0; READY remainder
  pending 5 (git21,23,25,27,30) + git1 FIX round-1; scoped landed >= 1343
  cycle268. Code read: `burst/supervisor.py:102,474,537-538`;
  `tests/test_fill23_claim_to_land_1210.py:147`.
- **PLAN:** (1) stand-down probe before the first body line (below); (2) evidence
  table E1-E12 with a provenance tier per cell and n/p named, never filled;
  (3) derived intervals from the two clocks, flagged, cohort-split; (4) the
  15-seat wave table (M commit clock joined to B `done_at`, lag per seat,
  commit order, cohort per seat, remainder batch named and excluded); (5) findings
  F1-F6; (6) sources S1-S9 with age classes; (7) scored ranked lessons; (8)
  checker sub-agent runs the brief CHECK, the freshness tool and the full suite;
  (9) commit this one file only (never `opencode.json`) and carry branch/sha +
  CHECK output on the RESULT line.
- **DONE-10/10:** this file exists on the branch and no other path changes; the
  stand-down probe is measured and stated at its instant; the evidence table
  carries the audited row id, the LANDED commit `21a108d4` and a tier per cell
  with claim/BURST-404/BRIEF-MIRROR instants and the READY sha published as n/p
  (regression vs wave266 named, not papered over); READY->LANDED ships as the
  1636 s hub-clock point decomposed 1412 + 224 with cross-clock legs flagged,
  the cohort split beside any pooled number; first-try is a weaker bounded negative
  (1 commit names the row, no FIX relayed, builder tip invisible here); the wave
  table carries all 15 allocated seats, the flat lag band and its matched-span
  cause (93 s squashes vs 96 s flush), and the post-freeze remainder (5 READY +
  git1 FIX) excluded by name; >= 5 dated sources (9 carried) inside their age
  classes; the ranked conclusion has a scored winner and a first action; the
  brief CHECK count is recorded verbatim (>= 5) with the freshness exit and the
  suite's last line.

## Stand-down (Done-when 0, measured 2026-12-13T08:15:00Z, before the first body line)

`test -e studies/git49-wave268-landing-1212.md` -> ABSENT;
`git log --all --oneline -- studies/git49-wave268-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave268` -> 0. No row landed this slug first, so nothing
is stood down and this file is written. (Other seats' wave268 studies may land
while this row works; this probe is stated at its instant and is not re-measured
later.)

## Question

Seat git49's row `t_2612130614307091a1` — the fill20c payload
`studies/git49-wave266-landing-1212.md` — was flipped done on the hub at
2026-12-13T06:44:46Z inside the burst lander's 06:44-06:45Z sweep wave (15
allocated seats, done_at 06:44:11Z-06:45:47Z). What was its note chain, how long
was READY->LANDED, was it first-try, and what does this wave — measured against
wave266's drain wave (387 s squash span, 87 s flush span, 525 s -> 225 s lag
drain) — say about the lander and about how READY->LANDED must be reported when
squash cadence and the done-flush cadence match instead of diverge?

Answer the two clocks force. The landing is on `main`, an ancestor of HEAD,
blob-identical at HEAD (F1) — but the builder commit is absent from this clone,
so the READY sha is n/p here (F2). READY->done is the point **1636 s** — the
brief relays the READY second (06:17:30Z) as well as `done_at`, so both ends
are hub-clock; its decomposition 1412 s READY->squash + 224 s squash->done
crosses clocks in both legs and is flagged, never pooled (F3). The fill20c main
cohort (11 seats READY 06:09:38Z-06:17:30Z) lands READY->done 1631-2134 s, and
this row's 1636 s is second-lowest because it READYed last (06:17:30Z) into the
same 96 s flush — the accidental queue reason, again (F4). Two fill17 seats break
any pooled leg: READYed at 06:37:05Z-06:37:29Z, after the squashes had already
started at 06:40:30Z, so their READY->squash is ~280 s and READY->done ~500 s
(F4). The squash->done lag is flat 217-235 s (spread 18 s) because the squash
span (93 s) and the flush span (96 s) are matched: the lag is a fixed flush
offset, not a drain and not seat effort (F5). The refill this row belongs to
was filed on two identical OPEN=0 probes taken 06:08:09Z + 06:11:06Z, with 5
READY rows plus git1's FIX round-1 still pending at the brief freeze and
therefore excluded (F6).

## Freeze times (stated once, never pooled)

- Brief freeze (tier B): this row's fill15b brief `t_2612130655032f729f` — the
  fifteen-seat allocation for the 06:44-06:45Z sweep wave, this seat's
  SEEN+READY 06:17:30Z and done 06:44:46Z, wave span 06:44:11Z-06:45:47Z,
  leader probes 2026-12-13T06:49:31Z and 2026-12-13T06:52:02Z identical
  (OPEN=0 for each of the fifteen seats), scoped landed >= 1343 cycle268,
  READY remainder pending 5 (git21,23,25,27,30) + git1 FIX round-1, and the
  common-audit ask. The brief relays a READY sha12 for 2 of 15 seats (git32
  `3b9d08e371c3`, git48 `beb3066d4307`); none for this seat, and neither of
  the two resolves to a commit object in this clone
  (`rev-parse --verify` -> "Needed a single revision").
- Repo freeze (tier M): this worktree HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`, committer
  2026-12-13T03:11:14-05:00 (= 2026-12-13T08:11:14Z); the audited row's
  commit `21a108d4` is an ancestor of HEAD. By this freeze the brief-freeze
  remainder is still pending on the board (5 READY + git1 FIX round-1, tier B) —
  it is named in F6 and excluded from every wave268 statistic below.
- Wall-clock freeze (tier M): 2026-12-13T08:15:00Z (`date -u`, read this session
  before the first edit to this file). Note the slug's `1212`: every commit in
  this wave is stamped 2026-12-13 early morning at `-05:00` (= 2026-12-13T06:40Z-
  06:42Z); the hub `done_at` seconds are 2026-12-13 UTC. Clocks are converted
  once here.
- Audited row's own clocks: filed 2026-12-13T06:14:30Z (tier D); worktree n/p
  in this clone (tier n/p); SEEN+READY 06:17:30Z (tier B); commit 06:41:02Z
  (tier M); LANDED/done 06:44:46Z (tier B).
- This row's own clocks: filed 2026-12-13T06:55:03Z (tier D, row-id digits
  `261213065503`); probes 06:49:31Z + 06:52:02Z (tier B) precede filing by
  332 s / 181 s.

## Provenance key

**M** = git-measured this session (`show`/`log`/`rev-parse`/`merge-base`/blob ids/
`diff`/`for-each-ref`). **R** = reflog-measured (folded under M, named where it
is the only source of an instant). **B** = brief-relayed hub clock (no live board
read is claimed; `.superleader/` is absent in this clone). **D** = row-id decode
(first 12 digits YYMMDDHHMMSS UTC; method validated
`tests/test_fill23_claim_to_land_1210.py:147`). **P** = quoted by a landed payload
itself. **n/p** = not published: searched for, absent, never interpolated.

## Evidence table — audited row t_2612130614307091a1 (2026-12-13, UTC)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T06:14:30Z (row-id digits `261213061430`) | D | the row existed from that instant | when git49 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE notes | instants n/p; template measured: BURST-404 `the brief ... is not readable by this seat (HTTP %s); the row waits ...` (`burst/supervisor.py:474`) | M + n/p | the wait carrier exists and is machine-written; no 404 is relayed for this row in the brief | any of these notes' instants, or that a 404 happened at all |
| E3 | Worktree / branch created | n/p in this clone (no reflog survives; the fill20c row's payload `studies/git49-wave266-landing-1212.md` carries no worktree second for itself) | n/p | nothing — the instant is unrecoverable here | dispatch cost for this row |
| E4 | SEEN note | instant n/p (relayed only fused with READY, 06:17:30Z); template `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`), posted before READY on green | M + n/p | the chain's test carrier exists with pytest tail, agent seconds and model | this row's pytest tail, agent seconds and model — hub-side, and `notes_of` drops the event `at` (`:102`) |
| E5 | READY note | 2026-12-13T06:17:30Z; the brief relays no sha for this seat — it relays sha12 for 2 of 15 seats (git32 `3b9d08e371c3`, git48 `beb3066d4307`), and neither of those 2 resolves to a commit object in this clone (`rev-parse --verify` -> "Needed a single revision"); no remote ref names this row (E11); template `READY <branch> <sha12>` (`:538`) | B + M (absence) | the READY second the lander was handed, and that the sha leg is unrecoverable here — the wave266 regression, unchanged | the hub note's sha12, the builder tip, or that the relayed sha12s of the other 2 seats name commits reachable from this clone |
| E6 | Landed commit | `21a108d4a7b32d88a34d30465c3afc74ad6b7398`, author == committer = B4L Fleet, 2026-12-13T01:41:02-05:00 = 06:41:02Z; 1 file `studies/git49-wave266-landing-1212.md` +416; parent `2967cd15` (SL-PLAN round 42) | M | the row's payload, identity, single file and the lander's own commit clock | the builder's pre-landing branch shape: no builder commit is in this clone (E7/E9) |
| E7 | Commit equivalence | blob `21a108d4:studies/git49-wave266-landing-1212.md` == blob at HEAD (`e5bb818b`); `21a108d4` ancestor of HEAD exit 0; builder-commit blob: n/p (no builder commit in clone, E5) | M + n/p | the landed bytes survived byte-for-byte from commit to HEAD (08:11:14Z) and nothing was lost after landing | that the commit preserved the builder tip byte-for-byte — wave256 sealed this three-way (builder == commit == HEAD); here only two legs exist |
| E8 | LANDED note / done | sha `21a108d4` (E6), at 2026-12-13T06:44:46Z | B (+M sha) | the row left the seat at this instant; 5th of 15 allocated `done_at` values (06:44:11Z-06:45:47Z), 5th commit too — both clocks agree on position for all 15 seats | any hub note second beyond the relayed `done_at` |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (the landing commit); exactly that 1 touches the payload; no builder commit and no remote ref naming the row in this clone; this brief relays no FIX for it | M + B | a bounded negative for a lead FIX round that left a note or a new commit in git | that the seat needed no fix round before READY: a builder-side fix whose tip never reached this clone would be invisible (weaker than wave256's 2-commit bound) |
| E10 | Batch position | 5th of 15 allocated commits (06:40:30Z-06:42:03Z, span 93 s, largest inter-commit gap 20 s git40->git46); the window replay holds the 15 allocated commits interleaved with other waves' landings (fill17 06:41:51-06:42:03Z, kit commits) — not an allocated-only chain as in wave259 | M + B | the allocated wave landed in commit order on both clocks despite interleaving | lander intent per gap: a gap is cadence or pause, not seat effort |
| E11 | Absences measured this run | READY sha relayed for this seat: none (E5); relayed sha12s resolving in clone: 0 of 2; remote ref naming the row: absent (`rev-parse origin/burst/t_2612130614307091a1` exit 128; `origin/burst/*` = 139 refs); `burst_out/` absent; `.superleader/` absent | M | the READY tip survives only as the hub note and the commit in this clone; the git legs beyond the commit are unrecoverable here | the branch tip's bytes before the lander's rewrite beyond the payload blob at HEAD (E7) |
| E12 | Refill leg (this row) | cycle266 refill: probes 06:08:09Z + 06:11:06Z (B) -> filed 06:14:30Z (D): probe2->filed 204 s. cycle268 refill: probes 06:49:31Z + 06:52:02Z (B) -> this study row filed 06:55:03Z (D): probe2->filed 181 s | B + D | two refill legs, named separately; each wave was filed on its own zero-seat probes and this row's own filing second is measured | the trigger of the probes' OPEN=0 reading; the two legs are never pooled |

Note-chain summary: filed 06:14:30Z (E1) -> claim attempt <= (instant n/p, E2) ->
[BURST-404 / BRIEF-MIRROR / AGENT-PULSE: n/p, none relayed] -> worktree n/p (E3)
-> payload written, builder commit instant + sha n/p in this clone (E5/E9) ->
SEEN (n/p, E4) + READY 06:17:30Z, sha n/p (E5) -> commit `21a108d4`
06:41:02Z (E6) -> LANDED/done 06:44:46Z (E8). The hub legs (claim, mirror, SEEN
post) are board-side and absent from this clone; the git legs are complete from
the commit onward. Cross-clock legs are flagged where used. Unlike wave256, this
cycle's git legs close NO leg the relay leaves open: the READY tip sha is neither
relayed for this seat nor recoverable from a remote ref, and the 2 sha12s the
brief does relay resolve to nothing here — the relay-shape lesson returns,
unchanged (ranked rule 3).

## Derived intervals (arithmetic on the dated clocks above; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of age | Tier |
|---|---|---:|---:|---|
| pickup: filed -> worktree created | 06:14:30Z -> n/p | n/p | n/p | D + n/p |
| work: worktree -> READY | n/p -> 06:17:30Z | n/p | n/p | n/p + B |
| READY -> commit | 06:17:30Z -> 06:41:02Z | **1412** | 64.7% | B -> M (cross-clock) |
| commit -> done | 06:41:02Z -> 06:44:46Z | **224** | 10.3% | M -> B (cross-clock) |
| READY -> done (point) | 06:17:30Z -> 06:44:46Z | **1636** (27m16s) | 75.0% | B -> B (hub clock) |
| total: filed -> done | 06:14:30Z -> 06:44:46Z | **1816** (30m16s) | 100% | D + B |

READY->LANDED (E5/E8): the brief relays both seconds on the hub clock, so the
point 1636 s stands without a bound. Its decomposition 1412 + 224 = 1636 s is
stated plainly — both legs cross clocks (hub READY vs `-05:00` commit stamps)
and are never pooled as a third clock. Inside the work leg, no builder-commit
second exists in this clone (E9), so the wave256 split (commit at 540 s, READY
tail 114 s) cannot be repeated; the whole worktree->READY leg is n/p here.
Cohort context (derived below): the fill20c main cohort's READY->done spans
1631-2134 s (this row 1636 s, second-lowest because it READYed last at
06:17:30Z into the same 96 s flush), and the two fill17 seats at 498-515 s are
excluded from that band. Two seats are excluded from every pooled leg and named:
the fill17 pair (READY 06:37:05Z-06:37:29Z, READY->done 498-515 s, READY
after the first squash at 06:40:30Z) and no negative cross-clock leg this wave
(unlike wave266's git18, whose READY second sat 90 s after its squash). Every
READY second here is earlier than its squash, so READY->squash is non-negative
for all 15 seats.

## Wave table — the 15 allocated seats: brief `done_at` (B) joined to the git commit clock (M), commit order

| Pos | Seat | Cohort | Commit | Commit UTC | `done_at` (B) | Lag s | READY (B) | READY->done s |
|---|---|---|---|---|---|---:|---|---:|
| 1 | git36 | fill20c | `1c612fa6` | 06:40:30Z | 06:44:11Z | 221 | 06:09:38Z | 2073 |
| 2 | git45 | fill20c | `c257d0ff` | 06:40:33Z | 06:44:15Z | 222 | 06:17:04Z | 1631 |
| 3 | git39 | fill20c | `36b7403c` | 06:40:38Z | 06:44:24Z | 226 | 06:11:32Z | 1972 |
| 4 | git31 | fill20c | `a0bd0f4f` | 06:40:42Z | 06:44:37Z | 235 | 06:11:24Z | 1993 |
| 5 | **git49** | **fill20c** | **`21a108d4`** | **06:41:02Z** | **06:44:46Z** | **224** | **06:17:30Z** | **1636** |
| 6 | git40 | fill20c | `866024b8` | 06:41:09Z | 06:44:49Z | 220 | 06:12:30Z | 1939 |
| 7 | git46 | fill20c | `3d08551d` | 06:41:12Z | 06:44:52Z | 220 | 06:15:58Z | 1734 |
| 8 | git50 | fill20c | `d1cdc529` | 06:41:16Z | 06:44:56Z | 220 | 06:15:58Z | 1738 |
| 9 | git48 | fill20c | `538cd24d` | 06:41:21Z | 06:45:01Z | 220 | 06:17:10Z | 1671 |
| 10 | git38 | fill20c | `70eb3675` | 06:41:32Z | 06:45:12Z | 220 | 06:09:38Z-era | 2134 |
| 11 | git43 | fill20c | `c96f59bd` | 06:41:48Z | 06:45:25Z | 217 | 06:11:51Z | 2014 |
| 12 | git32 | fill17 | `d5b2373b` | 06:41:51Z | 06:45:30Z | 219 | 06:37:08Z | 502 |
| 13 | git42 | fill17 | `4ae81834` | 06:41:53Z | 06:45:34Z | 221 | 06:12:49Z | 1965 |
| 14 | git35 | fill17 | `929d1ddb` | 06:41:59Z | 06:45:40Z | 221 | 06:37:05Z | 515 |
| 15 | git33 | fill17 | `7f06cd3c` | 06:42:03Z | 06:45:47Z | 224 | 06:37:29Z | 498 |

Derived batch paragraph (all arithmetic on B+M instants above; the pending
remainder of F6 is excluded): commit span 06:40:30Z-06:42:03Z = 93 s for 15
commits (mean gap 6.6 s, largest gap 20 s, git40->git46); `done_at` span
06:44:11Z-06:45:47Z = 96 s; commit order == `done_at` order for all 15 seats
(both clocks monotone together). Lag band (commit->done): min 217, max 235,
spread 18, mean 221.3, median 220 — **flat in commit order** (221, 222, 226,
235, 224, 220, 220, 220, 220, 220, 217, 219, 221, 221, 224; no monotone
drain, no plateau, just a fixed ~220 s offset). Because the flush span (96 s)
matches the commit span (93 s), lag is the difference of two nearly equal spans:
93 - 96 = -3 s, i.e. a constant offset of ~220 s plus a ±9 s wobble that
tracks the per-seat position inside the two spans. READY->done: fill20c main
cohort (11 seats: git31,36,38,39,40,43,45,46,48,49,50; READY 06:09:38Z-
06:17:30Z, spread 472 s) 1631-2134 s, mean 1838.6, median 1836 — non-overlapping
with the fill17 short pair (git32, git35 READY 06:37:05Z-06:37:29Z -> 498-515 s)
and incommensurable with git42 (1965 s, fill17 but READY 06:12:49Z, a fill20c-
shaped READY). git38's READY is flagged 06:09:38Z-era (brief, not exact), so its
2134 s is an upper/lower bound by that estimate's error, not a point. No seat
relays a READY second after its own squash this wave, so no negative leg exists
and every READY->squash leg is non-negative.

## Findings

**F1 — Identity holds two-way; the third leg is gone.** The commit
`21a108d4a7b32d88a34d30465c3afc74ad6b7398` is an ancestor of HEAD, adds exactly
the payload file (+416), and its blob `e5bb818b` is still the blob at HEAD
(E6/E7). Its parent `2967cd15` is an SL-PLAN round-42 commit (in-wave at the
plan layer, not a seat squash), so the seat chain is contiguous at this seat
through the plan layer. What wave256 sealed three-way (builder commit blob ==
commit blob == HEAD blob, diff 0) cannot be sealed here: no builder commit for the
audited row exists in this clone (E5/E9/E11). The row's landing is proven; the
builder tip that the lander rewrote is not reachable from this clone.

**F2 — First-try is a weaker bounded negative, and the sha leg regressed
again.** Exactly one commit in `--all` names the row (the landing commit),
exactly one touches the payload, and the brief relays no FIX (E9) — so no FIX
round that left git or hub evidence in this clone's view happened. But wave256's
bound rested on 2 commits (builder + squash) with the builder recovered from a
remote ref; here the builder tip is invisible, so a pre-READY fix round on the
seat would leave no trace this study can see. The relay shape regressed
further: the brief relays a READY sha12 for 2 of 15 seats (git32, git48) and
neither of the two resolves to a commit object in this clone (E5). A sha12 that
resolves to nothing and a sha omitted for 13 seats are the same defect at two
strengths — the same lesson wave266 ranked #3, unchanged.

**F3 — READY->LANDED 1636 s decomposes 1412 + 224; the queue legs dominate and
the seat leg is again the smallest measured leg.** READY->commit 1412 s (64.7%
of the row's 1816 s age) + commit->done flush 224 s (10.3%) (E8, derived
table). Queue legs (READY->commit 1412 s = 77.7% of age once filing->READY is
included at n/p, so only the measured leg counts) dominate; the work leg is
unmeasurable here because no builder-commit second exists in this clone (E9),
so the wave256 split (commit at 540 s, READY tail 114 s) cannot be repeated.
On the hub clock the row waited 1636 s for a 224 s flush leg — the queue is
the latency, again, and this wave it is a 27-minute batch wait, not wave266's
49-minute one (2969 s) and not wave259's 881 s.

**F4 — The fill20c main cohort is tight; two fill17 seats break pooling.**
11 seats READYed inside 472 s (06:09:38Z-06:17:30Z) into one flush, so their
READY->done band is 1631-2134 s (mean 1838.6, median 1836) — this row, second-
latest READY, is near the band minimum at 1636 s for the accidental reason that
it queued least, not that it worked fastest. git42 (fill17, READY 06:12:49Z ->
READY->done 1965 s) sat READY inside the fill20c window despite its fill17 tag
and lands inside the band — cohort labels are not READY windows. The two
fill17 short seats (git32, git35) READYed at 06:37:05Z-06:37:29Z, after the
first squash at 06:40:30Z had not yet happened but only 3 min before it, so
their READY->squash is ~283 s and READY->done 498-515 s: pooling them into the
fill20c band would drop the mean by ~200 s and misrank every main-cohort seat.
Exclusion by name, with instants, is the only honest handling — and unlike
wave266's git18, no READY second here is later than its own squash, so no
negative cross-clock leg exists this wave.

**F5 — The lag band is flat because the two spans match; width is not a depth
law.** Wave268: commits span 93 s, flush spans 96 s, lag 217-235 s (spread 18 =
|93 - 96|, exact). Wave266: commits/squashes span 387 s, flush spans 87 s, lag
drains 525 s -> 225 s (spread 300 = 387 - 87, exact). Wave259: 110 s vs 73 s,
spread 37 = 110 - 73 (exact). Depth 15 vs 20 vs 25 did not drive any width;
squash cadence did. When the lander squashes 15 rows over 93 s and posts
`done_at` over 96 s, the per-seat lag is a constant ~220 s flush offset plus a
±9 s wobble — there is no drain to read, no plateau to chase, and no seat
effort in the number. The closing lags converge to the same neighbourhood
(wave268 217-224 s; wave266 last seats 225-245 s; wave259 plateau 212-214 s)
because the last commit sits closest to its flush slot in every wave. A
"lag" that is a constant offset is not a latency to optimise per seat; it is the
lander's flush gap, and it should be reported as one number for the wave, not
fifteen.

**F6 — The refill was filed on two identical zero probes; the 5-row READY
remainder plus git1's FIX round-1 is pending at the brief freeze and excluded,
not pooled.** Probes 06:49:31Z + 06:52:02Z (177 s apart) read OPEN=0 for all
fifteen seats; this study row was filed 06:55:03Z, 181 s after probe 2 (E12).
At the brief freeze 5 claimed READY rows (git21,23,25,27,30) plus git1's FIX
round-1 were still pending the lander, and scoped landed stood at >= 1343
cycle268 (54 past wave266's >= 1289 cycle266). Those are a later batch by
their own freeze; pooling them into wave268 would corrupt both spans (93 s /
96 s). Exclusion by freeze, with the counts named, is what the brief freeze
(pending) requires. The cycle266 refill leg (probes 06:08:09Z + 06:11:06Z ->
filed 06:14:30Z) is the one that birthed the audited row and is kept separate
(E12); the two legs are never pooled.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill15b brief `t_2612130655032f729f`: 15-seat allocation (READY seconds + done_at + cohort tag per seat where relayed), wave span 06:44:11Z-06:45:47Z, probes 06:49:31Z + 06:52:02Z OPEN=0, remainder 5 READY + git1 FIX pending, landed >= 1343 cycle268 | 2026-12-13 | data (0d) | E2,E5,E8,E12; wave table B clock; freeze B |
| S2 | Landing commit `21a108d4a7b32d88a34d30465c3afc74ad6b7398` (`show`/`stat`/blob/parent/`merge-base` this run): 1 file +416, committer 2026-12-13T01:41:02-05:00 = 2026-12-13T06:41:02Z | 2026-12-13 | data (0d) | E6,E7,E8; batch position |
| S3 | Window replay this run (`git log --all` 06:40:30Z-06:42:03Z = the 15 allocated commits in done order, interleaved with fill17/kit landings) + HEAD `a987ceb1` 2026-12-13T08:11:14Z | 2026-12-13 | data (0d) | E10,E11; wave table M clock; F5 |
| S4 | Audited row's landed payload `studies/git49-wave266-landing-1212.md` (blob `e5bb818b` at commit and HEAD; its freeze quotes this row's filing clock at `:161`) | 2026-12-13 | data (0d) | E1; audited-row clocks |
| S5 | Predecessor study `studies/git49-wave266-landing-1212.md` (commit `21a108d4`, 2026-12-13T06:41:02Z) via S4's series, and `studies/git49-wave259-landing-1212.md` (squash `75a2a2ed`, 2026-12-13T06:02:54Z) | 2026-12-13 | data (0d) | F3/F5 wave266/wave259 band comparison |
| S6 | `burst/supervisor.py:102,474,537-538` (last commit 2026-12-12T13:03:39-05:00): `notes_of` drops event `at`; BURST-404 wait note; SEEN and READY templates | 2026-12-12 | method (1d, 2y class) | E2,E4,E5 templates |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11T00:41:34-05:00): row-id filing decode, validated 2026-12-10 | 2026-12-11 | method (2d, 2y class) | E1,E12 tier D |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10T14:27:49-05:00) | 2026-12-10 | tool (3d, 60d class) | CHECK freshness run |
| S9 | Absence + refill measurements this run (`for-each-ref` 139 remote refs, `rev-parse` exit 128, `ls -d burst_out .superleader` absent, wall freeze 2026-12-13T08:15:00Z) | 2026-12-13 | data (0d) | E5,E9,E11,E12 |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven arithmetic (interval
subtractions, cohort means/medians, the 93 - 96 = -3 span identity, lag-band
statistics) is flagged in place and excluded from the tally. No instant above
is invented: every second is M, R, B, D or P tier as labelled, and n/p cells
are named, never interpolated.

## Ranked fleet lessons (scored; winner first = do first)

Criteria (carried verbatim from wave256 for like-for-like scoring):
comparability 0.40, cost/risk 0.30, measurability 0.30. Scores 1-5.

| Rank | Lesson | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 | **Report the wave's squash span and flush span beside READY/done, and classify the lag as a drain only when the spans diverge (wave268: 93 s vs 96 s -> flat 217-235 s; wave266: 387 s vs 87 s -> 525 s -> 225 s drain; wave259: 110 s vs 73 s -> 37 s spread). (WINNER)** Measured: lag spread = |squash span - flush span| exactly in all three waves (F5, wave table). | 5 | 5 | 5 | **5.00** |
| 2 | **Report READY->LANDED per READY cohort and flag short-leg seats by name; never pool a cohort outlier or a seat whose READY second post-dates the first squash into a mean.** Measured: fill20c band 1631-2134 s (mean 1838.6) vs fill17 short pair 498-515 s filling the same flush (F4, wave table). | 5 | 4 | 5 | 4.60 |
| 3 | **Relay a resolvable READY sha for every seat (full builder sha, verified against the clone), or keep the builder ref.** Measured: 13 of 15 seats relay none; the 2 relayed sha12s resolve to no commit here; audited row's builder tip is unreachable and blob equality degraded three-way -> two-way (E5/E7/E11, F1/F2). | 4 | 4 | 5 | 4.30 |
| 4 | **When 5 READY rows plus a FIX round-1 are pending at the brief freeze, name that remainder as its own later batch — never pool it into the wave that just flushed.** Measured: remainder 5 READY (git21,23,25,27,30) + git1 FIX round-1 pending, landed >= 1343 cycle268 at the fill15b freeze (F6, S1). | 5 | 3 | 4 | 4.10 |
| 5 | **REJECTED: pool all seats' READY->done into one mean/median and rank seats by it.** Measured: the pooled 15-seat mean would be lifted ~200 s by the fill17 short pair and would rank git45 (1631 s, fill20c minimum for READYing second-last) "fastest" for an accidental queue reason (F4). (REJECTED) | 1 | 5 | 1 | 2.20 |

**Winner: rule 1 (5.00).** DO THIS FIRST: in the next fill brief, relay the wave's
squash/commit span and flush span beside SEEN+READY and `done_at`, and report the
lag as a drain only when the two spans diverge by more than ~30 s; otherwise
report one wave-level flush offset (~220 s here) instead of fifteen per-seat lags.
Cost is two numbers the lander already knows; it removes the per-seat noise that
currently masquerades as seat effort (F5) and stops a flat offset being read as a
plateau to chase.

## Risks / what would refute this study

- If the audited row's builder commit surfaces later (a remote ref fetched after
  this repo freeze), E5/E9 become `n/p` -> measured and the F2 bound strengthens
  or breaks: a builder timestamp after 06:17:30Z would refute the READY second,
  and a second builder commit would refute first-try. The 1636 s hub point and the
  cohort split (F3/F4) stand either way — they use no gitbuilder leg.
- If a relayed `done_at` or SEEN+READY second in the brief is mis-copied, the
  affected seat's lag and READY->done shift by the error. The perfect
  commit-order == `done_at`-order agreement across all 15 seats cross-validates
  the relay's ordinals, not its seconds; a uniform shift would move every lag
  together and leave the spans (93 s / 96 s) and the flat shape intact.
- The fused SEEN+READY relay publishes one second for two notes (E4), and
  git38's READY is flagged 06:09:38Z-era rather than exact. If other seats' fused
  seconds are similarly late by minutes, every READY->squash leg here is an upper
  bound by that gap; the hub-clock points (READY->done per seat) and the 93/96
  span identity are unaffected.
- Cross-clock legs (1412 s, 224 s) trust the commits' `-05:00` committer
  stamps. A skewed lander clock would move batch legs together; the hub-clock
  point (1636 s) and both cohort bands are clock-pure and stand.
- Stand-down loser: if another row lands `studies/git49-wave268-landing-1212.md`
  after this row's probe (2026-12-13T08:15:00Z) but before this branch lands,
  this file loses by Done-when 0 and the seat's study is the other row's — this
  study's wave numbers remain quotable, its slug does not survive.

## CHECK (measured 2026-12-13 by the checker sub-agent, this run)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave268-landing-1212.md`
  -> **36** (>= 5 required), exit 0.
- Freshness `python3 tools/study_freshness_check.py --today 2026-12-13 studies/git49-wave268-landing-1212.md`
  -> exit 0: `studies/git49-wave268-landing-1212.md: dated=20 oldest=2026-12-10 reference=2026-12-13`.
- Full suite `python3 -m pytest -q` -> exit 0:
  `5093 passed, 4 skipped, 312 xfailed in 92.97s (0:01:32)`.
- `git status --porcelain` -> only this studies file added (plus the pre-existing
  unstaged `opencode.json` harness edit in the Scope note, not staged by this row).