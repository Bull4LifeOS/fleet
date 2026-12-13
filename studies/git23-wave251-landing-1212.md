# git23 wave251 landing 1212: auditing my own fill21 row t_261213015205048f74 — filed 2026-12-13T01:52:05Z (row-id decode), SEEN+READY 02:10:46Z, LANDED squash `41a098b0c3c0` 2026-12-13T02:25:53Z, done 02:29:11Z — first-try as relayed (no FIX on any of the 22 allocation lines), READY->done 1105 s (17th-shortest of the 19 timed seats, 3rd-longest), READY->squash 907 s (82.1% of READY->done), filed->READY 1121 s = 50.4% of filing->done 2226 s, but 3rd by done_at of 22

Study date: 2026-12-12
Seat: git23 · Audited row: t_261213015205048f74 (fill21 SL-GOAL study; its landed payload is
`studies/git23-wave247-landing-1212.md`, 1 file) · This (fill22) row: t_2612130236322baf43
Slug: `git23-wave251-landing-1212.md` · File: `studies/git23-wave251-landing-1212.md`

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git23-wave251-landing-1212.md` -> ABSENT before this row's first write;
`studies/*wave251*` -> 0 files; `git log --all --oneline -- studies/git23-wave251-landing-1212.md`
-> 0 lines. No other row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22 brief (cycle251 replacements); the burst_lander
  landed git rows (done_at 02:29:07Z-02:29:52Z on 2026-12-13), zeroing the twenty-two
  allocated seats, leader probes 02:30:39Z and 02:33:20Z each OPEN=0, scoped landed >=1125
  (cycle251). This worktree branch is `burst/t_2612130236322baf43` at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (tier M).
- Repo freeze (tier M): HEAD `fead2d08` (above); the audited squash `41a098b0c3c0` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:03:34Z (`date -u`, read this session before the
  first edit to this file; the fleet study date stays 2026-12-12 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC).
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run; `tools/` holds
`study_freshness_check.py`), so this 5-part note ships inside the row's only file, as in
`studies/git23-wave247-landing-1212.md:35-37`.

- ASKS: audit my own just-landed fill21 row t_261213015205048f74 (brief chain: SEEN+READY
  2026-12-13T02:10:46Z -> LANDED squash `41a098b0c3c0`, done 02:29:11Z): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, then >=5 dated
  sources + ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (git23 wave247, same tiered-table form) instead
  of rebuilding the method. What is new here: this wave mixes 16 fill21 study seats with
  fill3g/fill20b seats and 3 SL rows (git5/git18/git28 relay no SEEN+READY second at all),
  and the READY spread (888 s) is now 4.5x wave247's (198 s) while the done window stays
  45 s — so READY->done rank and done_at rank diverge far harder than last wave, and the
  audit must grade first-try as a bounded negative (tier B) while proving the landed
  payload single-file in git (tier M) and splitting READY->done at the squash second.
- DATA: (a) brief clocks (B): SEEN+READY 02:10:46Z, done 02:29:11Z, probes
  02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125 cycle251, 21 sibling allocation lines;
  (b) measured in this clone (M): squash `41a098b0c3c0` (parent `fce19d09c99a`, author ==
  committer, both 2026-12-12T21:25:53-05:00 = 2026-12-13T02:25:53Z, 1 file +227 -0), blob at
  the squash == blob at HEAD (`c9a6a69449f0`) for the payload, ancestor exit 0, exactly one
  commit in `--all` names the audited row id, builder sha `8a1d5f5627ec` (stated in-tree at
  `studies/git23-wave247-landing-1212.md:221`) absent here (`git cat-file` fatal);
  (c) the 21 sibling allocations' SEEN+READY/done seconds (19 timed, 3 SL rows untimed)
  from the same brief for the wave251 band.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) leg decomposition (filed / READY / squash / done); (4) wave251 position of the 22
  allocated seats by done_at and READY->done; (5) first-try graded as a bounded negative;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E10 tiered, every leg
  point-valued from relayed or measured clocks, first-try graded in bounded form,
  8 counted dated sources, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My fill21 row t_261213015205048f74 went SEEN+READY -> LANDED in the wave251 sweep. What does
its note chain prove, where did its 2226 s of life actually go, was it first-try, and what
should the fleet do first?

Answer in its own terms: first-try as relayed — no allocation line in this brief relays a
FIX for any seat, and git23's SEEN and READY share one second (02:10:46Z), the code's normal
same-second shape (`burst/supervisor.py:537-538`); the landed payload is single-file in git
(tier M); READY->done is 1105 s, 17th-shortest of the 19 timed seats (3rd-longest) yet 3rd
by done_at of all 22; and 907 s of READY->done (82.1%) is READY->squash lander wait, while
the longest leg of the row's life remains filing->READY, 1121 s = 50.4% of 2226 s.

## Evidence table — audited row t_261213015205048f74

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:52:05Z (row-id digits `261213015205`; same instant stated in-tree at `studies/git23-wave247-landing-1212.md:93`) | D | the row existed from that instant | when git23 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | not relayed by the fill22 brief for this row | B-negative | the brief gives this seat no claim-side clocks, so none are quoted | any claim/pulse second (NIC: brief silent, hub notes absent here) |
| E3 | SEEN + READY at / by / sha | 2026-12-13T02:10:46Z, both notes that second; READY sha not relayed | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, READY sha = branch head at `:538`); same-second posting is the code's normal shape | the READY note's sha text (NIC: brief relays none) |
| E4 | FIX rounds | none relayed for git23 or any of the 22 allocation lines | B-negative | as relayed, the row landed on its first READY (first-try, bounded) | that a FIX with no brief trace never existed (hub notes are not in this clone) |
| E5 | Builder tip | sha `8a1d5f5627ec8d607a1956f56813f5af42814d12` stated in-tree (`studies/git23-wave247-landing-1212.md:221`); `git cat-file` fatal here | M (statement) + M-negative (object) | the landed file itself names its builder tip; that object is not resolvable in this clone | equality of the builder tip against the landed squash (builder bytes NIC) |
| E6 | Landed squash | `41a098b0c3c0e1784f1bb051bf980cb2e83770b6`, parent `fce19d09c99af6ccbd6040f02f6ab27243185140`, author == committer, both 2026-12-12T21:25:53-05:00 = 2026-12-13T02:25:53Z, 1 file +227 -0 (`studies/git23-wave247-landing-1212.md`) | M | the payload, its single file and its landing instant; exactly one commit in `--all` names this row id (`41a098b`, measured this run) | the pre-squash builder bytes (E5, NIC) |
| E7 | Squash equivalence | blob `c9a6a69449f0` at `41a098b0c3c0` == blob at HEAD for the payload; ancestor exit 0 | M | the lander squashed exactly one FILES path and nothing after it changed the payload | equality against the builder's pre-squash bytes (NIC) |
| E8 | LANDED note / done_at | sha `41a098b0c3c0`, done 2026-12-13T02:29:11Z, 198 s after the squash commit | B (+M for sha) | the row left the seat at this instant; squash->done = 198 s | any hub note second beyond the relayed `done_at` |
| E9 | Leg latencies | filing->READY 1121 s; READY->squash 907 s; squash->done 198 s; READY->done 1105 s; filing->done 2226 s (37m06s) | B + D + M | every leg a point value; READY->squash = 82.1% of READY->done; filing->READY = 50.4% of the life | the split of filing->READY into claim/wait/work (NIC, E2) |
| E10 | Refill leg (this fill22 row) | done 02:29:11Z -> probe 02:30:39Z (88 s, OPEN=0) -> probe 02:33:20Z (249 s, OPEN=0) -> this row filed 2026-12-13T02:36:32Z (D) = 441 s after done, 192 s after probe 2 | B + D | the fill22 wave was filed 192 s after the second OPEN=0 probe (wave247: 190 s, `studies/git23-wave247-landing-1212.md:93`) | the trigger instant inside the probe->file interval |

## Wave position — wave251 allocated seats (22, by done_at)

Tier B SEEN+READY/done seconds from this brief, tier M squash stamp for git23 only, tier D
filing. READY->done recomputed this run (stdlib `datetime`). These twenty-two are the
allocated zeroed seats, not a claimed complete wave census. Three seats (git5 SL-C,
git18 SL-A, git28 SL-G) relay no SEEN+READY second, so they carry no latency and are
counted in the 22 but not in the 19 timed seats.

| Pos | Seat | SEEN+READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git42 | 02:10:16Z | 02:29:07Z | 1131 |
| 2 | git49 | 02:10:25Z | 02:29:09Z | 1124 |
| 3 | git23 | 02:10:46Z | 02:29:11Z | 1105 |
| 4 | git24 | 02:10:55Z | 02:29:14Z | 1099 |
| 5 | git21 | 02:11:51Z | 02:29:16Z | 1045 |
| 6 | git22 | 02:12:16Z | 02:29:18Z | 1022 |
| 7 | git30 | 02:12:16Z | 02:29:20Z | 1024 |
| 8 | git18 (SL-A) | — (not relayed) | 02:29:22Z | — |
| 9 | git28 (SL-G) | — (not relayed) | 02:29:24Z | — |
| 10 | git26 | 02:13:09Z | 02:29:27Z | 978 |
| 11 | git16 | 02:13:58Z | 02:29:29Z | 931 |
| 12 | git12 | 02:14:03Z | 02:29:31Z | 928 |
| 13 | git15 | 02:14:10Z | 02:29:33Z | 923 |
| 14 | git20 | 02:14:33Z | 02:29:35Z | 902 |
| 15 | git14 | 02:16:01Z | 02:29:37Z | 816 |
| 16 | git17 | 02:16:44Z | 02:29:39Z | 775 |
| 17 | git19 | 02:16:47Z | 02:29:42Z | 775 |
| 18 | git11 | 02:17:12Z | 02:29:44Z | 752 |
| 19 | git13 | 02:17:15Z | 02:29:46Z | 751 |
| 20 | git5 (SL-C) | — (not relayed) | 02:29:48Z | — |
| 21 | git29 | 02:23:14Z | 02:29:50Z | 396 |
| 22 | git50 | 02:25:04Z | 02:29:52Z | 288 |

Derived wave numbers (all recomputed this run): done span **45 s** (02:29:07Z-02:29:52Z);
READY seconds spread **888 s** (02:10:16Z-02:25:04Z); READY->done range **288-1131 s**
(843 s band), median 928 s over the 19 timed seats. Git23's 1105 s is 17th-shortest of the
19 (3rd-longest, behind only git49 1124 s and git42 1131 s) yet its done_at is 3rd of 22:
done flips compress into the 45 s sweep window while READY seconds spread over 888 s, so
READY->done is now almost a pure inverted copy of READY order — the earlier a seat READYed,
the longer its headline latency, mechanically. Git23's squash sits 11 s behind git49's
(parent `fce19d09c99a`, 2026-12-13T02:25:42Z, tier M) and 8 s ahead of git24's
(`f31ebdcf60f0`, 2026-12-13T02:26:01Z, tier M): squashes were committed in rapid sequence
02:25:34Z-02:27:00Z, then done flips posted in the 45 s window above, 127 s after the last
squash in that chain (`50e7c3a0d496`, git50-wave249, 2026-12-13T02:27:00Z, tier M). No
allocated brief line relays a FIX; git23 is first-try as relayed, joining all 21 siblings
(tier B bounded negative: a sibling FIX with no brief trace would not show). The 3 SL rows
relay no READY second at all, so even their first-try grade rests on the same bounded
negative with one fewer clock.

## Findings

**F1 — First-try as relayed, and the landed payload is FILES-clean in git.** One READY second
(02:10:46Z), no FIX relayed (E3/E4), and the squash diff is the single study file (E6/E7):
the seat landed on its first READY with nothing outside FILES. The bound matters: "no FIX"
is tier B (the brief's silence), while "payload is one file" is tier M. Grading this row
bare "first-try (proven)" would overstate the B leg; grading it merely "landed" would hide
that the brief chain is FIX-free for all 22 seats — including the 3 SL rows whose silence
carries even less.

**F2 — READY->done 1105 s is mostly lander wait, not seat work — more so than last wave.**
READY->squash (907 s, 82.1%) + squash->done (198 s) compose the headline latency; the
seat's own work ended at the READY second by construction (`burst/supervisor.py:538` posts
READY at the branch head). Wave247 measured the same split at 78.8%
(`studies/git23-wave247-landing-1212.md:92`); the lander share rose 3.3 points while the
seat did identical work. Quoting 1105 s as seat speed misattributes four-fifths of it to
the wrong actor — a landed row's READY leg measures the lander queue and the sweep
batching (F3), nothing about the builder.

**F3 — The sweep inversion is now total: rank by READY order, never by done_at or by
READY->done.** READY seconds span 888 s and done seconds span 45 s, so READY->done is
determined by READY time alone: git50 READYed last (02:25:04Z) and therefore posts the
shortest latency ever audited at this seat (288 s); git23 READYed 3rd-earliest yet posts
the 3rd-longest latency and the 3rd-earliest done_at. Wave247 already warned that done_at
order is a sweep artefact (git23: 16th by done_at, tied-5th by latency,
`studies/git23-wave247-landing-1212.md:154-157`); this wave flips the same seat to the
opposite corner (3rd by done_at, 17th-shortest by latency) purely because its READY second
moved earlier in the spread. Any seat league table built on either number alone is reading
the sweep, not the fleet.

**F4 — The longest leg is still filing->READY (1121 s, 50.4%), and it is still the least
instrumented.** Half this row's life elapsed before its READY second, yet the brief relays
no claim, BURST-404, BRIEF-MIRROR or AGENT-PULSE clocks for this row (E2, NIC), so the leg
cannot be split into claim wait vs work from fleet evidence. The share fell from wave247's
74.2% (2916 s of 3929 s) because this row READYed 1121 s after filing rather than 2916 s —
but the leg still dominates, for the third consecutive git23 audit (wave241: RED->pulse
3981 s, 62.8%, `studies/git23-wave241-landing-1212.md` F2). The instrumented leg remains
the smaller one.

**F5 — The refill cadence is now a measured constant, and the payload chain is
self-grounding.** Done->probe2->this-row-filed is 192 s this wave against 190 s last wave
(E10); two consecutive probes at OPEN=0 followed by filing ~190 s later is the fleet's
actual refill latency, stated here as B+D so it can be compared next wave rather than
felt. The payload itself is the minimal delta: one file added (+227 lines at the squash),
blob unchanged to HEAD (E7), and the file it added is this seat's own prior audit
(`studies/git23-wave247-landing-1212.md`) — as in F5 of wave247, this study cites the
landed file whose landing it audits, and that file's READY line (E5) again names a
builder sha that is not resolvable in this clone, the same NIC shape three audits running.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth (does the
rule remove a measured leg or a measured misattribution), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split every landed row's READY->done at the squash second — READY->squash (907 s here, 82.1%) and squash->done (198 s) quoted separately — because the seat's work ends at READY (`burst/supervisor.py:538`) and the first leg is lander-queue time, not builder speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Never rank seats by done_at or by READY->done in a sweep (git23: 3rd of 22 by done_at, 17th-shortest of 19 by READY->done; git50: last by done_at, shortest by latency): with a 45 s done window against an 888 s READY spread both numbers are sweep artefacts, READY->done merely inverted.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Grade first-try in bounded form — "first-try as relayed (B, no FIX on the allocation lines) / payload single-file (M)" — never bare "first-try", so a brief-silent FIX cannot harden into a proven negative downstream.** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Quote the longest-leg share beside every row latency (filing->READY 50.4% here, still the largest leg for the third git23 audit running): it is the leg a READY->done headline hides.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Relay claim-side clocks (claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE) and READY seconds for SL rows (git5/git18/git28 relay none here) on allocation lines as routinely as done_at: without them the dominant leg (E9, 1121 s) and 3 of 22 seats stay NIC and un-auditable.** | 4 | 5 | 3 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote READY->squash and squash->done separately on
every landing audit, because 82.1% of this row's headline latency is lander wait and no
seat-speed conclusion survives without the split.** Rule 2 lands next: this wave proves
both rankings invert mechanically, and git23 occupies opposite corners in consecutive
waves. Rule 3 keeps the first-try verdict honest in both directions (B negative, M
payload). Rule 4 keeps the 50.4% pre-READY leg visible next to every latency headline.
Rule 5 names the instrumentation gap F4/F5 measure: the dominant leg and the SL seats
carry no relayed clocks to audit against.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22 brief (row t_2612130236322baf43): git23 allocation line (SEEN+READY 02:10:46Z, done 02:29:11Z), 21 sibling allocations with READY/done seconds (3 SL rows done-only), probes 02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125 (cycle251) | 2026-12-13 | tool (60d) | E2-E4, E8-E10; wave table; F1-F5 |
| S2 | git replay this session at HEAD `fead2d08`: squash `41a098b0c3c0e1784f1bb051bf980cb2e83770b6` (parent `fce19d09c99a`, author == committer 2026-12-12T21:25:53-05:00, 1 file +227 -0), blob `c9a6a69449f0` == HEAD blob, ancestor exit 0, builder sha `8a1d5f5627ec` fatal, neighbour squashes `fce19d09`/`f31ebdcf`/`50e7c3a0` | 2026-12-13 | tool (60d) | E5-E8; F1, F3, F5 |
| S3 | tool: landed payload — `studies/git23-wave247-landing-1212.md` at squash `41a098b0c3c0` and at HEAD (227 lines, blob `c9a6a69449f0`), builder-sha statement at `:221`, refill filing instant at `:93` | 2026-12-13 | tool (60d) | E1, E5, E7; F5 |
| S4 | tool: burst supervisor note writers — `burst/supervisor.py:537-538` SEEN then READY-with-sha (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E3; F2 |
| S5 | tool: lander gate — `superleader/land_gate.py` `decide()` newest-READY-decides and FIX-after-READY hold (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E4; F1 |
| S6 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S7 | method: FILES-acceptance census — `studies/files-section-acceptance-1210.md` (last touch `caf53db`, 2026-12-10): dirty-tree staging cause named for outside-FILES FIXes | 2026-12-10 | method (2y) | E4 context; F1 |
| S8 | method: seat precedent — `studies/git23-wave247-landing-1212.md` F2/F4/E9/E10 (2026-12-12): pre-READY leg dominance, 190 s probe->file refill, tiered evidence form reused here | 2026-12-12 | method (2y) | F2-F5; form |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share and rank above | 2026-12-13 | proven math | E9, E10; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every tool
source inside the 60-day threshold at the 2026-12-12 reference date; no number above rests
on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave251-landing-1212.md` -> **28** (>= 5, Done-when 1; measured this session and by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave251-landing-1212.md` -> exit 0, `dated=16 oldest=2026-12-09 reference=2026-12-12`, no STALE line (measured this session and by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, in 160.06 s; ran by the checker sub-agent. This study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612130236322baf43`; sha `7486a00b41fe6f4971a80c756972d0d53ba9750e` — the commit that first added this file alone (one file). The brief CHECK, freshness and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **28** >= 5 required; freshness exit 0 `dated=16` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git23-wave251-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
