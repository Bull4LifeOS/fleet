# git38 wave238 landing 1212: auditing my own fill19 row t_261212193028bd79a1 — rc1/rc125 stall BURST 23:07:12Z, SEEN+READY 23:32:19Z sha `636b84ec8f0c`, squash `b1769a5` 23:40:58Z, done 23:43:43Z — stall recovery 1507 s, READY->done 684 s as a point (brief-relayed READY second), wave238 lag 165 s in a falling 188 s -> 155 s band, filing->done 15195 s with 85.6% pre-BURST

Study date: 2026-12-12
Seat: git38 · Audited row: t_261212193028bd79a1 (SL-GOAL fill19 study row, cycle216 replacement; its
payload is `studies/git38-wave216-landing-1212.md`) · This (fill4d) row: t_261212235747a0f13b
Slug: `git38-wave238-landing-1212.md` · File: `studies/git38-wave238-landing-1212.md`
Vehicle landed by the audited row: `studies/git38-wave216-landing-1212.md` (squash
`b1769a51879b856fb64e597aa9173c910e40f846`, 1 file +259 -0)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git38-wave238-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git38-wave238-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave238` -> 0. No row landed this slug first, so nothing is stood
down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill4d brief (cycle238 replacements); burst_lander
  flips 23:43:38Z-23:43:46Z zeroed git11/git20/git38/git13, leader probes 2026-12-12T23:53:06Z
  and 2026-12-12T23:55:22Z each OPEN=0, scoped landed >=1014 (cycle238), other-open-rows:
  git16/git19 READY pending lander (23:48:19Z / 23:48:21Z), git23 RED-push watch only.
  This worktree branch is `burst/t_261212235747a0f13b` at HEAD
  `ba8c4b8a621952bef9abf81da45791ba31f86dea`, committer 2026-12-12T18:57:45-05:00 =
  2026-12-12T23:57:45Z (tier M).
- Repo freeze (tier M): HEAD `ba8c4b8` (above); the audited squash `b1769a5` is an ancestor
  of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T00:04:43Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-12 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only), so this 5-part note ships inside the row's only file,
as in `studies/git38-wave216-landing-1212.md:41-76`.

- ASKS: audit my own just-landed row t_261212193028bd79a1 (brief: done 23:43:43Z, rc1/rc125
  stall BURST 23:07:12Z -> SEEN+READY 23:32:19Z sha `636b84ec8f0c`): its note chain
  claim/BURST -> SEEN+READY at/sha -> LANDED sha/at, the stall-recovery and READY->LANDED
  latencies, first-try or FIX rounds, its place in the wave238 drain, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git38-wave206` -> `git38-wave216` -> this file)
  instead of rebuilding the method. What is new here: (a) the stall leg is a *point*
  recovery — BURST second and READY second are both relayed, so BURST->READY = 1507 s and
  READY->done = 684 s are measured, not the [187 s, 7558 s] bracket wave216 was stuck with;
  (b) wave238 placement 3 of 4 allocated seats, lag 165 s in a falling band; (c) a
  payload-internal row-id mismatch in the wave216 file (E10) that no prior audit graded.
- DATA: (a) brief clocks (B): BURST 23:07:12Z, SEEN+READY 23:32:19Z sha `636b84ec8f0c`,
  done 23:43:43Z, probes 23:53:06Z/23:55:22Z OPEN=0, scoped landed >=1014 cycle238;
  (b) measured in this clone (M): squash `b1769a5` (parent `ccbab94`, tree `861d7797`,
  author == committer = landing bot, both 2026-12-12T18:40:58-05:00 = 23:40:58Z, 1 file
  +259), blob at `b1769a5` == blob at HEAD for the wave216 file (ancestor exit 0, diff
  0 lines), builder sha `636b84ec8f0c` absent (`git cat-file` fatal), subject branch
  absent local and remote; (c) siblings git11/git20/git13 squashes read the same way.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave238 table for the 4 allocated seats; (4) stall-leg decomposition (pre-BURST /
  BURST->READY / READY->squash / squash->done); (5) first-try bounded negative;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave238 table
  (4 seats, parent chain), stall legs point-valued (1507 s / 684 s), 11 dated sources,
  ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill19 row t_261212193028bd79a1 stalled (rc1/rc125 BURST 23:07:12Z), recovered to
SEEN+READY 23:32:19Z, and landed in wave238 at 23:43:43Z. What does its note chain prove,
what did the stall cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: the stall recovery is 1507 s (BURST->READY) and the row then moved
READY->done in 684 s as a *point value*, because this brief relays the READY second
(23:32:19Z) that wave216 never had; 85.6% of filing->done (13004 s of 15195 s) is pre-BURST
cohort wait, not stall cost; its squash->flip lag 165 s sits in wave238's falling
188 s -> 155 s band (flip span 8 s minus squash span 41 s = -33 s); and there is no FIX
round in evidence — one relayed stall attempt, then one successful READY->LANDED (F5).

## Evidence table — audited row t_261212193028bd79a1

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T19:30:28Z (row-id digits `261212193028`) | D | the row existed from that instant | when git38 claimed it |
| E2 | Claim / pickup | no carrier in this clone: subject branch absent local and remote (0 refs named `193028` among 150 remote heads, measured), board not in clone | NIC | the seat claimed it between filing and the BURST note, by construction | the claim second; the pickup-to-work split |
| E3 | BURST stall note | 23:07:12Z, class rc1/rc125 (brief wording: "rc1/rc125 stall BURST") | B (instant/class) + M (code meaning) | a pre-READY failed attempt at a named second; rc 125 = turn cut after `STALL_S` = 7*60 s with no new output, rc 124 = budget cut (`burst/supervisor.py:36,183-184,215-216`); rc124/rc125 are the door's fault and the chain tries the next door (`:398`) | which door/model, the attempt seconds, or whether rc1 and rc125 were two attempts or one note's two tokens |
| E4 | SEEN + READY at / sha | 23:32:19Z, sha `636b84ec8f0c` | B (at/sha) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); same-second posting is the code's normal shape | the builder tip's bytes: `git cat-file 636b84ec8f0c` is fatal here; the branch is gone |
| E5 | Builder commits | no local or origin ref for this row; single landed squash (E6) | NIC | the seat committed before READY | every commit second and diff before the squash |
| E6 | Landed squash | `b1769a51879b856fb64e597aa9173c910e40f846`, parent `ccbab9419081` (git20), tree `861d7797`, author == committer = landing bot, both 2026-12-12T18:40:58-05:00 = 23:40:58Z, 1 file +259 -0 (`studies/git38-wave216-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | sha `b1769a5`, at 23:43:43Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 165 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `45055198c9d5` at `b1769a5` == blob at HEAD for the wave216 file; `git diff b1769a5..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E9 | First-try / FIX | exactly 1 squash in `--all` names the row; this brief relays no FIX for git38; the one pre-READY failure relayed is the BURST stall (E3) | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:110-138`) | a hub FIX note with no git trace; whether the stall was one attempt or two |
| E10 | Payload row-id mismatch | wave216 file line 4 and its READY section (line 252) spell this row `t_26121219302200ca197`; the squash subject and this brief spell it `t_261212193028bd79a1`. `git log --all --grep=193022` finds no commit for the `00ca197` spelling | M + B | the landed payload's internal row spelling disagrees with the commit that landed it, in two places | which spelling the builder's brief carried, or when the divergence entered |
| E11 | Stall + READY latencies | filing->BURST 13004 s; BURST->READY 1507 s (25m07s); READY->squash 519 s; squash->done 165 s; READY->done 684 s (11m24s); filing->done 15195 s (4h13m15s) | B + D + M | every leg is a point value (all four clocks relayed or measured); pre-BURST share 85.6%, BURST->READY share 9.9% | the split of BURST->READY into requeue/claim/work (NIC) |
| E12 | Refill leg (this fill4d row) | done 23:43:43Z -> probe 23:53:06Z (563 s, OPEN=0) -> probe 2026-12-12T23:55:22Z (699 s, OPEN=0) -> this row filed 2026-12-12T23:57:47Z (D) = 844 s after done, 145 s after probe 2 | B + D | the fill4d wave was filed 145 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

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
| 3 | git38 | `b1769a5` | 23:40:58Z | 23:32:19Z | 23:43:43Z | 165 | 684 |
| 4 | git13 | `2136e2878466` | 23:41:11Z | 23:37:09Z | 23:43:46Z | 155 | 397 |

Derived wave numbers (all stdlib, this run): squash span **41 s** (23:40:30Z-23:41:11Z),
flip span **8 s** (23:43:38Z-23:43:46Z), span difference **-33 s**; lags fall strictly
188 -> 172 -> 165 -> 155 s as READY seconds spread over 526 s (23:28:23Z-23:37:09Z)
collapse into an 8 s flip window. git38's READY->done 684 s is third of 4, between
git20's 849 s and git13's 397 s — ordinary position for a READY posted at 23:32:19Z.

## Findings

**F1 — The stall cost is the BURST->READY leg (1507 s), and it is small against the row's
life.** Of 15195 s filing->done, 13004 s (85.6%) elapsed before the BURST note even posted:
that is cohort/claim wait, not stall. The named stall recovery — BURST 23:07:12Z to
SEEN+READY 23:32:19Z — is 1507 s (9.9%), and the post-recovery READY->done leg (684 s,
4.5%) is unremarkable inside wave238 (siblings 397-915 s). A report quoting only
"stalled row landed" hides that the stall was a tenth of the row's life; a report quoting
only filing->done hides that it happened at all. Both legs need their own stamp (E11).

**F2 — This brief closes the bracket wave216 could not.** In wave216 the READY second was
NIC and READY->LANDED was only the band [187 s, 7558 s] (`studies/git38-wave216-landing-1212.md`
F6). Here the brief relays BURST and READY seconds, so READY->done is a point value
684 s = READY->squash 519 s + squash->flip 165 s, and the identity closes exactly.
The fix is already fleet habit in the small (`studies/git50-wave227-landing-1212.md`
was described in its commit subject as the first relayed READY second on n=3;
`studies/git7-wave196-landing-1212.md` proved the same relay) — wave238 shows it now
carrying a stall leg as well as a landing leg.

**F3 — Wave238 lags fall because flips compress, not because later seats are faster.**
READY span 526 s -> squash span 41 s -> flip span 8 s. With the span difference at -33 s,
the squash->flip offsets decrease 188 s -> 155 s across the four seats by construction:
each seat's lag is the accumulated flip-gap minus squash-gap. git38's 165 s is position
3 of 4 in that arithmetic, not a seat-speed reading (cf. wave216 F2, where the same
identity ran the other way).

**F4 — The landed payload misspells its own row id, twice, and the gate cannot see it
(E10).** The wave216 payload's header (its line 4) and READY stanza (its line 252) name
`t_26121219302200ca197`; the landing squash subject and this brief name
`t_261212193028bd79a1`. The gate reads hub notes, never payload text
(`superleader/land_gate.py:110-138`), so the error lands cleanly and the row still audits
correctly only because the commit subject carries the right id. A one-line grep of the
payload header against the branch name before READY would have caught it; nothing in the
chain checks it today.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence, one stall attempt.**
Exactly one squash names this row (E9), the gate's newest-READY rule means the landed
READY is the 23:32:19Z one with SEEN before it and no FIX after it in any relayed
evidence, and this brief names no FIX for git38. But "first-try" unqualified would lie:
the BURST rc1/rc125 note at 23:07:12Z is a failed pre-READY attempt (rc 125 = stall cut,
`burst/supervisor.py:215-216`), so the honest grade is "one stall-recovery round, then a
clean READY->LANDED" — attempt class named, FIX count zero-in-evidence.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader derives
the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already has),
**C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Relay the BURST second and the READY second/sha on every fill brief, as this one does (BURST 23:07:12Z, READY 23:32:19Z `636b84ec8f0c`): it turns the stall leg and READY->done into point values (1507 s, 684 s) instead of wave216's bracket.** | 5 | 5 | 4 | 5 | **19** |
| 2 | **Quote the span difference (flip span minus squash span) before any lag comparison: wave238 is -33 s (8 s - 41 s), so lags fall 188 s -> 155 s by construction and no seat's 165 s is a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Stamp four clocks per stalled row — filed, BURST, READY, squash/flip — and report the pre-BURST share (85.6% here), because it is the only leg a stall headline hides.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Grep the payload header and READY stanza row id against the branch name before posting READY: the wave216 payload spelled `19302200ca197` twice against the landed `193028bd79a1`, and the gate reads hub notes, not payload text.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Grade stall recoveries in the bounded form — attempt class (rc1/rc125) + recovery leg + "FIX rounds: none in evidence" — never bare "first-try" for a row with a BURST note.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 2 (20/20) — DO THIS FIRST: quote the -33 s span difference before any
wave238 lag, because at -33 s the 188 s -> 155 s fall is arithmetic, and git38's 165 s
means nothing until that is said.** Rule 1 lands next: it is what made this file's
1507 s stall leg and 684 s READY->done point values at all, and it costs one relayed
second per brief. Rule 3 keeps the 85.6% pre-BURST wait visible next to the stall
headline. Rule 4 is the cheapest hygiene fix in the table (one grep before READY).
Rule 5 stops "first-try" overstating a recovered stall.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill4d brief (row t_261212235747a0f13b): audited row done 23:43:43Z, BURST 23:07:12Z, SEEN+READY 23:32:19Z sha `636b84ec8f0c`, four allocations with READY seconds/shas, probes 23:53:06Z/23:55:22Z OPEN=0, scoped landed >=1014 (cycle238) | 2026-12-12 | tool (60d) | E3/E4/E7/E11/E12; F1, F2, F5 |
| S2 | git replay this session at HEAD `ba8c4b8`: squash chain `90fa338` -> `44418ea` (git11) -> `ccbab94` (git20) -> `b1769a5` (git38, full `b1769a51879b856fb64e597aa9173c910e40f846`, parent `ccbab9419081`, tree `861d7797`, 1 file +259) -> `2136e28` (git13), blob `45055198c9d5` == HEAD blob, ancestor exit 0, builder sha `636b84ec8f0c` fatal, subject branch absent local/remote | 2026-12-12 | tool (60d) | E5/E6/E8/E9; F1, F3, F4 |
| S3 | method: the audited row's own landed payload — `studies/git38-wave216-landing-1212.md` (squash `b1769a5`, 2026-12-12): header line 4 and READY line 252 row spelling `19302200ca197`, its [187 s, 7558 s] bracket (F6), its clocks/tiers form reused here | 2026-12-12 | method (2y) | E10; F2, F4 |
| S4 | method: the seat chain before it — `studies/git38-wave206-landing-1212.md` and `studies/git38-wave174-landing-1212.md` (git38 landing audits, 2026-12-12) | 2026-12-12 | method (2y) | chain form; F2 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): rc 124 budget cut / rc 125 stall cut at `:215-216`, door-fault handling `:398`, BURST no-change note `:527`, SEEN `:537` / READY `:538` writers, `notes_of` drops `at` `:102-106` | 2026-12-12 | tool (60d) | E3/E4; F5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-138` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F4, F5 |
| S7 | method: rc125/rc1 forensics — `studies/push-failure-forensics-1210.md` (2026-12-10): rc125 is an agent-door stall code, never a push exit code; rc1 cannot classify alone | 2026-12-10 | method (2y) | E3 classing; F5 |
| S8 | method: stall-recovery precedent — `studies/git15-wave204b-landing-1212.md` (2026-12-12): BURST rc125->rc1->requeue row graded against the same supervisor code | 2026-12-12 | method (2y) | E3; F1, F5 |
| S9 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` (2026-12-10) and `studies/ready-to-landed-wait-1210.md` (2026-12-10) | 2026-12-10 | method (2y) | F2 bracket-to-point contrast |
| S10 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta and span above | 2026-12-12 | proven math | E11/E12; wave table |

Dated tally: S1-S11 = 11 dated sources (S11 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-12 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave238-landing-1212.md` -> **25** (>= 5, Done-when 1; measured this session on the committed file — see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave238-landing-1212.md` -> exit 0, `dated=21`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, measured this session; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261212235747a0f13b`; sha `496da12c03c0c0b872d2b22f6125d3158fe94448` — the commit that first added this file alone (one file +223 lines). The brief CHECK, freshness tool and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **25** >= 5 required; freshness exit 0 `dated=21` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git38-wave238-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
