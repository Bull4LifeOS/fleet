# git11 wave238 landing 1212: auditing my own fill10 row t_261212214634dc0a4f — SEEN+READY in todo 23:28:23Z sha `416a406e9160` (brief tier B, absent in this clone), squash `44418ea` 23:40:30Z, done 23:43:38Z — READY->done 915 s (longest of the 4 allocated seats), lag 188 s (largest), filing->done 7024 s with 87.0% pre-READY, wave238 lag fall 188 s -> 155 s is a -33 s span difference, not seat speed

Study date: 2026-12-12
Seat: git11 · Audited row: t_261212214634dc0a4f (SL-GOAL fill10 study row; its payload is
`studies/git11-wave228-landing-1212.md`) · This (fill4d) row: t_2612122357424be8e4
Slug: `git11-wave238-landing-1212.md` · File: `studies/git11-wave238-landing-1212.md`
Vehicle landed by the audited row: `studies/git11-wave228-landing-1212.md` (squash
`44418ea9d0c0`, full `44418ea9d0c0ee0b0e80de3557733d83904a1fd3`, 1 file +392 -0)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git11-wave238-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git11-wave238-landing-1212.md` -> 0 lines. No row
landed this slug first, so nothing is stood down and this file is written. (The one
wave238 study already in the clone is a different seat's file,
`studies/git38-wave238-landing-1212.md`, 2026-12-12.)

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill4d brief (cycle238 replacements); burst_lander
  flips 23:43:38Z-23:43:46Z zeroed git11/git20/git38/git13, leader probes
  2026-12-12T23:53:06Z and 2026-12-12T23:55:22Z each OPEN=0, scoped landed >=1014
  (cycle238), other-open-rows: git16/git19 READY pending lander (23:48:19Z / 23:48:21Z),
  git23 RED-push watch only. This worktree branch is `burst/t_2612122357424be8e4` at
  HEAD `515968e353b54325358e1757e39c21c7df61283f`, committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z (tier M).
- Repo freeze (tier M): HEAD `515968e` (above); the audited squash `44418ea` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:17:56Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-12 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run), so this
5-part note ships inside the row's only file, as in
`studies/git11-wave228-landing-1212.md:13-81` and `studies/git38-wave238-landing-1212.md:39-70`.

- ASKS: audit my own just-landed row t_261212214634dc0a4f (brief: SEEN+READY in todo
  23:28:23Z sha `416a406e9160`, done 23:43:38Z) [fill10]: its note chain claim ->
  SEEN pytest line -> READY at/sha -> LANDED sha/at, the READY->LANDED latency,
  first-try or FIX rounds, its place in the wave238 drain, then >=5 dated sources and
  a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze
  times; never invent numbers.
- BEST: extend this seat's own audit chain (wave228 payload above -> this file) and
  cross-check against the same wave's git38 audit, instead of rebuilding the method.
  What is new here: (a) git11 is wave238 position 1 — earliest READY (23:28:23Z) yet
  the longest READY->done (915 s) and largest lag (188 s), so it is the cleanest case
  that lag position is span arithmetic, not seat speed; (b) a two-sha split the wave38
  file did not need to stress: the brief's READY sha `416a406e9160` is absent in this
  clone while the squash `44418ea` is present, and the payload's own READY stanza
  deferred its sha to the row note; (c) this payload's row-id spelling is clean in all
  three places checked, unlike git38's wave216 payload.
- DATA: (a) brief clocks (B): SEEN+READY in todo 23:28:23Z sha `416a406e9160`, done
  23:43:38Z, flips 23:43:38Z-23:43:46Z, probes 23:53:06Z/23:55:22Z OPEN=0, scoped
  landed >=1014 cycle238; (b) measured in this clone (M): squash `44418ea` (parent
  `90fa3388`, tree `475020bc`, author == committer = B4L Fleet, both
  2026-12-12T18:40:30-05:00 = 23:40:30Z, 1 file +392), blob at `44418ea` == blob at
  HEAD for the wave228 file (ancestor exit 0, diff 0 lines), builder sha
  `416a406e9160` absent (`git cat-file` fatal), exactly 1 commit in `--all` names the
  row id, no local or remote ref names `214634dc0a4f`; (c) siblings git20/git38/git13
  squashes read the same way (parent chain below).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave238 table for the 4 allocated seats; (4) latency decomposition (filing /
  READY / squash / flip legs); (5) first-try bounded negative; (6) sources;
  (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave238 table
  (4 seats, parent chain), latencies point-valued (727 s / 188 s / 915 s / 7024 s),
  10 dated sources, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My fill10 row t_261212214634dc0a4f posted SEEN+READY in todo at 23:28:23Z and landed in
wave238 at 23:43:38Z. What does its note chain prove, what did READY->LANDED cost, was
it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->done is 915 s as a *point value* (READY->squash 727 s +
squash->flip 188 s), the longest of the 4 allocated seats — but that is position
arithmetic, not slowness: READY seconds spread over 526 s collapse into an 8 s flip
window (span difference -33 s), so the earliest READY mechanically carries the largest
lag; 87.0% of filing->done (6109 s of 7024 s) is pre-READY wait; and there is no FIX
round and no relayed stall attempt in evidence for this row (F4).

## Evidence table — audited row t_261212214634dc0a4f

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T21:46:34Z (row-id digits `261212214634`) | D | the row existed from that instant | when git11 claimed it |
| E2 | Claim / pickup | no carrier in this clone: 0 refs named `214634dc0a4f` in `git branch -a` and in `git ls-remote origin` (measured), board not in clone | NIC | the seat claimed it between filing and the SEEN note, by construction | the claim second; the pickup-to-work split |
| E3 | SEEN + READY at / sha | in todo 23:28:23Z, sha `416a406e9160` | B (at/sha) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha = `git rev-parse HEAD` truncated to 12 at `:532,538`); the payload's own READY stanza (`studies/git11-wave228-landing-1212.md:389`) defers the tip sha to the row note, matching this relayed sha's role | the builder tip's bytes: `git cat-file 416a406e9160` is fatal here; the branch is gone |
| E4 | Builder commits | no local or origin ref for this row; single landed squash (E5) | NIC | the seat committed before READY | every commit second and diff before the squash |
| E5 | Landed squash | `44418ea9d0c0ee0b0e80de3557733d83904a1fd3`, parent `90fa3388d06d623c6b69bacc71cf9afab1ee760d`, tree `475020bc`, author == committer = B4L Fleet, both 2026-12-12T18:40:30-05:00 = 23:40:30Z, 1 file +392 -0 (`studies/git11-wave228-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | sha `44418ea`, at 23:43:38Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 188 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `e65bb3979b58` at `44418ea` == blob at HEAD for the wave228 file; `git diff 44418ea..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row (`--grep` = 1 hit, measured); this brief relays no FIX and no BURST/stall attempt for git11 | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX note with no git trace; any failed attempt before the SEEN note |
| E9 | Payload row-id spelling | wave228 file line 3 (header), line 47 (branch name) and line 389 (READY stanza) all spell `t_261212214634dc0a4f`, matching the squash subject | M | no payload-internal row-id mismatch in this payload (contrast E10 in `studies/git38-wave238-landing-1212.md:98`) | which spelling the builder's brief carried |
| E10 | Latencies | filing->READY 6109 s; READY->squash 727 s; squash->done 188 s; READY->done 915 s (15m15s); filing->done 7024 s (1h57m04s); pre-READY share 87.0%, READY->done share 13.0% | B + D + M | every leg is a point value (READY, squash and flip clocks all relayed or measured) | the split of filing->READY into claim/work (NIC) |
| E11 | Refill leg (this fill4d row) | done 23:43:38Z -> probe 23:53:06Z (568 s, OPEN=0) -> probe 2026-12-12T23:55:22Z (704 s, OPEN=0) -> this row filed 2026-12-12T23:57:42Z (D) = 844 s after done, 140 s after probe 2 | B + D | the fill4d wave was filed 140 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave238 allocated seats (4 commits, one parent chain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at` and
READY seconds from this brief, tier D filing from row-id digits. Lags and ages are stdlib
`datetime` arithmetic recomputed this run, never inherited. Parent chain is consecutive:
`90fa338` -> git11 `44418ea` -> git20 `ccbab94` -> git38 `b1769a5` -> git13 `2136e28`.
These four are the allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git11 | `44418ea9d0c0` | 23:40:30Z | 23:28:23Z | 23:43:38Z | 188 | 915 |
| 2 | git20 | `ccbab9419081` | 23:40:49Z | 23:29:32Z | 23:43:41Z | 172 | 849 |
| 3 | git38 | `b1769a51879b` | 23:40:58Z | 23:32:19Z | 23:43:43Z | 165 | 684 |
| 4 | git13 | `2136e2878466` | 23:41:11Z | 23:37:09Z | 23:43:46Z | 155 | 397 |

Derived wave numbers (all stdlib, this run): squash span **41 s** (23:40:30Z-23:41:11Z),
flip span **8 s** (23:43:38Z-23:43:46Z), span difference **-33 s**; lags fall strictly
188 -> 172 -> 165 -> 155 s as READY seconds spread over 526 s (23:28:23Z-23:37:09Z)
collapse into an 8 s flip window. git11's READY->done 915 s is first of 4 only because its
READY second is earliest — the same arithmetic the git38 audit states from position 3
(`studies/git38-wave238-landing-1212.md:142-147`).

## Findings

**F1 — Earliest READY, longest READY->done: position, not pace (E10, wave table).** Of
7024 s filing->done, 6109 s (87.0%) elapsed before READY: that is cohort/claim wait, not
landing cost. The READY->done leg (915 s) is the wave's longest, and git11's lag (188 s)
its largest, purely because the 23:28:23Z READY is 526 s ahead of the last READY while
every flip lands inside 8 s. A league table ranking seats by lag or READY->done would rank
git11 last on both and be measuring the clock, not the seat. Quote the -33 s span
difference first (ranked rule 1).

**F2 — Two shas, two jobs: the absent READY sha is expected, not a loss (E3, E5, E7).**
The brief's READY sha `416a406e9160` does not resolve in this clone (`git cat-file`
fatal), while the squash `44418ea` does. Neither absence nor presence is anomalous: the
supervisor writes READY with the builder branch head's first 12 chars
(`burst/supervisor.py:532,538`), the lander then rewrites that head into a squash, and
the branch ref is gone afterward. The payload's own READY stanza (`studies/git11-wave228-landing-1212.md:389`,
2026-12-12) already encodes this split — branch named in the file, tip sha deferred to
the row note. What proves nothing was lost is not sha identity but blob equivalence (E7):
the file landed is byte-identical to the file at HEAD 2026-12-12. Conflating the two shas
in either direction — "READY sha missing, landing unverifiable" or "squash present, READY
proven" — manufactures a problem or a proof that neither clock carries.

**F3 — The pre-READY leg is the row's life (87.0%), and it is the leg with no clock.**
6109 s of 7024 s sit between filing (21:46:34Z, tier D) and the relayed SEEN+READY second
(23:28:23Z, tier B); inside it, claim and work are NIC (E2). Quoting only "915 s
READY->done" hides that seven-eighths of the row's life happened before READY existed;
quoting only filing->done hides the same thing from the other side. The honest headline
for a wave238 seat is the pair: pre-READY share and READY->done leg, each with its tier.

**F4 — First-try in the bounded sense: zero FIX rounds in evidence, attempts before
SEEN are NIC (E8).** Exactly one squash names this row (E9/E5), the gate's newest-READY
rule means the landed READY is the 23:28:23Z one with SEEN before it and no FIX after it
in any relayed evidence, and this brief names no FIX and no stall for git11. Unlike the
git38 seat in the same wave (`studies/git38-wave238-landing-1212.md:158-164`), there is
no relayed BURST attempt to qualify the grade — but claim/work before SEEN is NIC (E2),
so "first-try" unqualified would still overclaim: the honest grade is "zero FIX rounds in
evidence; pre-SEEN attempts not in clone".

**F5 — This payload passes the row-id grep git38's failed (E9).** Header, branch name
and READY stanza all spell `t_261212214634dc0a4f` identically. That is a pass on a check
nothing enforces (`superleader/land_gate.py` reads hub notes, never payload text), so
it reads as builder hygiene, not gate output — and it is exactly the one-grep-before-READY
habit ranked rule 5 keeps, now with a same-wave pass and a same-wave fail as its two
examples.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg readable as-is), **C2** replayability (a second reader derives the same
numbers from labelled clocks), **C3** cost (5 = a habit the fleet already has),
**C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the wave span difference (flip span minus squash span) before any lag or READY->done comparison: wave238 is -33 s (8 s - 41 s), so git11's wave-largest 188 s lag and 915 s READY->done are position arithmetic from the earliest READY, not a seat-speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Keep the READY sha and the squash sha as separate labelled clocks: `416a406e9160` (B, absent in clone) proves the READY was posted; `44418ea` (M) proves what landed; prove equivalence by blob (`e65bb3979b58` == HEAD), never by sha identity.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Relay the READY second and sha on every fill brief, as this one does (23:28:23Z, `416a406e9160`): it turns READY->done into a point value (915 s) instead of a bracket.** | 5 | 4 | 4 | 5 | **18** |
| 4 | **Report the pre-READY share beside every filing->done headline: 87.0% here (6109 s of 7024 s), because it is the only leg no landing clock measures.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Grep the payload header, branch name and READY stanza row id before posting READY, and grade first-try only in bounded form: this payload passes all three spellings (E9); git38's wave216 payload failed two.** | 4 | 4 | 4 | 4 | **16** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -33 s span difference before any
wave238 lag, because at -33 s git11's 188 s / 915 s are arithmetic consequences of the
earliest READY second, and any ranking built on them ranks clocks, not seats.** Rule 2
next: it stops the absent `416a406e9160` reading as a loss and the present `44418ea`
reading as READY proof. Rule 3 is what made this file's point values possible at all.
Rule 4 keeps the 87.0% pre-READY wait visible. Rule 5 is the cheapest hygiene fix in
the table (one grep before READY), with a same-wave pass to copy.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill4d brief (row t_2612122357424be8e4): audited row SEEN+READY in todo 23:28:23Z sha `416a406e9160`, done 23:43:38Z, four allocations with READY seconds/shas, probes 23:53:06Z/23:55:22Z OPEN=0, scoped landed >=1014 (cycle238) | 2026-12-12 | tool (60d) | E3/E6/E11; F1, F4 |
| S2 | git replay this session at HEAD `515968e`: squash chain `90fa338` -> `44418ea` (git11, full `44418ea9d0c0ee0b0e80de3557733d83904a1fd3`, parent `90fa3388`, tree `475020bc`, 1 file +392) -> `ccbab94` (git20) -> `b1769a5` (git38) -> `2136e28` (git13), blob `e65bb3979b58` == HEAD blob, ancestor exit 0, builder sha `416a406e9160` fatal, subject branch absent local/remote | 2026-12-12 | tool (60d) | E2/E4/E5/E7/E8; F1, F2, F4 |
| S3 | method: the audited row's own landed payload — `studies/git11-wave228-landing-1212.md` (squash `44418ea`, 2026-12-12): header line 3, branch line 47, READY line 389 row spelling and sha deferral, its CHECK counts | 2026-12-12 | method (2y) | E3/E9; F2, F5 |
| S4 | method: the seat chain before it — `studies/git11-wave218c-landing-1212.md` and `studies/git11-wave191-landing-1212.md` (git11 landing audits, 2026-12-12) | 2026-12-12 | method (2y) | chain form; F3 |
| S5 | method: same-wave sibling audit — `studies/git38-wave238-landing-1212.md` (2026-12-12): wave238 table recomputed here independently, its payload-mismatch finding (E10 there) used as the F5 contrast | 2026-12-12 | method (2y) | wave table; F1, F5 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` `:102-106`, head sha read `:532`, SEEN `:537` / READY `:538` writers with `sha[:12]` | 2026-12-12 | tool (60d) | E3; F2 |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E8; F4, F5 |
| S8 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` (2026-12-10) and `studies/ready-to-landed-wait-1210.md` (2026-12-10) | 2026-12-10 | method (2y) | F1/F3 leg framing |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta and span above | 2026-12-12 | proven math | E10/E11; wave table |

Dated tally: S1-S10 = 10 dated sources (S10 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-12 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave238-landing-1212.md` -> **26** (>= 5, Done-when 1; measured this session on the committed file — see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave238-landing-1212.md` -> exit 0, `dated=19 oldest=2026-12-09 reference=2026-12-12`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 73.50s** (exit 0, measured this session via the checker; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612122357424be8e4`; sha `db48c2b35ecc8e426fb7bc917ff282e990c71fb2` — the commit that first added this file alone (one file). The brief CHECK, freshness tool and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **26** >= 5 required; freshness exit 0 `dated=19` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). This second commit restates that sha with the measured outputs.

## FILES

- studies/git11-wave238-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
