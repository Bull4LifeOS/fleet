# git20 wave238 landing 1212: auditing my own fill10 row t_261212214636b7175c — SEEN+READY 23:29:32Z sha `765dbad5c5a9`, squash `ccbab94` 23:40:49Z, done 23:43:41Z — READY->done is a point 849 s (READY->squash 677 s + squash->flip 172 s), filed->READY 6176 s is 87.9% of filed->done 7025 s, and the payload's own wall freeze splits that pre-READY leg into 4948 s to finished-content plus 1228 s finished->READY; wave238 position 2/4, lag 172 s in the falling 188 s -> 155 s band (span difference -33 s)

Study date: 2026-12-12
Seat: git20 · Audited row: t_261212214636b7175c (SL-GOAL fill10 study row, cycle-228
replacement; its payload is `studies/git20-wave228-landing-1212.md`) · This (fill4d)
row: t_261212235745d21a53
Slug: `git20-wave238-landing-1212.md` · File: `studies/git20-wave238-landing-1212.md`
Vehicle landed by the audited row: `studies/git20-wave228-landing-1212.md` (squash
`ccbab941908184da89066c0785e43ebbd89bca41`, 1 file +456 -0)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git20-wave238-landing-1212.md` -> ABSENT before this row's first
write; `git log --all --oneline -- studies/git20-wave238-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written.
The sibling `studies/git38-wave238-landing-1212.md` (same fill4d wave, git38's own
allocation) is a different slug and is cited here as a source, not a stand-down.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill4d brief (cycle238 replacements); the
  burst_lander landed git rows done_at 23:43:38Z-23:43:46Z zeroing git11/git20/
  git38/git13, leader probes 2026-12-12T23:53:06Z and 2026-12-12T23:55:22Z each
  OPEN=0 identical, scoped landed >=1014 (cycle238); other open rows git16/git19
  READY pending lander (23:48:19Z / 23:48:21Z), git23 RED-push watch only. This
  worktree branch is `burst/t_261212235745d21a53` at HEAD
  `515968e353b54325358e1757e39c21c7df61283f`, committer 2026-12-12T20:10:19-05:00
  = 2026-12-13T01:10:19Z (tier M).
- Repo freeze (tier M): HEAD `515968e` (above). The audited payload is present at
  HEAD with blob `a8303200c3ee20d429162563f0f45675b4f81590` (`git rev-parse
  HEAD:<path>`, measured this run); its path log is a single create (E5).
- Wall-clock freeze (tier M): 2026-12-13T01:19:26Z (`date -u`, read this session
  before the first edit to this file; the fleet study date stays 2026-12-12 per
  the slug and the brief cycle).

## Provenance key

**M** = git/code-measured this session. **B** = brief-relayed hub clock (no live
board read is claimed; hub note instants are not in this clone — `notes_of` drops
`at`, `burst/supervisor.py:102-106`, and `.gitignore:8` excludes `.superleader/`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **F** = self-stated
freeze quoted from the landed payload. **P** = quoted by a landed file in this
clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run; `tools/`
holds `study_freshness_check.py`), so this 5-part note ships inside the row's only
file, as in `studies/git20-wave228-landing-1212.md:51-102`.

- ASKS: audit git20's just-landed row t_261212214636b7175c (brief: done 23:43:41Z,
  SEEN+READY in todo 23:29:32Z sha `765dbad5c5a9`): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, then >=5
  dated sources + ranked fleet lesson (first = do first). Cite row ids + note
  timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own chain (`git20-wave216b` -> `git20-wave228` -> this
  file) plus the same-wave sibling `git38-wave238`, instead of rebuilding the
  method. What is new here: (a) the payload's wall freeze (2026-12-12T23:09:04Z,
  tier F) splits filed->READY into filed->finished 4948 s and finished->READY
  1228 s, so "87.9% pre-READY" stops being one lump; (b) wave238 position 2/4 with
  the -33 s span difference read on this seat's own row; (c) the payload-internal
  row-id check that git38's wave216 payload failed (E10) — this payload passes it.
- DATA: (a) brief clocks (B): SEEN+READY 23:29:32Z sha `765dbad5c5a9`, done_at
  23:43:41Z, flips 23:43:38Z-23:43:46Z, probes 23:53:06Z/23:55:22Z OPEN=0, scoped
  landed >=1014 cycle238; (b) measured in this clone (M): squash header from
  `git log -- <path>` (`ccbab9419081`, parent `44418ea9d0c0` git11, tree
  `2fa49acf`, committer 2026-12-12T18:40:49-05:00 = 23:40:49Z, subject names the
  row, 1 file +456), HEAD blob `a8303200`, path log = 1 create, `--all --grep`
  = 1 commit, READY/content shas `765dbad5c5a9`/`f8d3040f…` not cat-file-able
  here, builder branch absent; (c) siblings git11/git38/git13 read the same way
  from `studies/git38-wave238-landing-1212.md:110-121` and this brief.
- PLAN: (1) stand-down check (done first, red grep recorded); (2) evidence table
  with a tier per cell; (3) wave238 table for the 4 allocated seats; (4) chain
  decomposition (filed->finished / finished->READY / READY->squash / squash->done);
  (5) first-try bounded negative + payload row-id grep; (6) sources; (7) ranked
  lessons; (8) CHECK, freshness, full suite via the checker sub-agent.
- DONE-10/10: 10/10 — stand-down measured, evidence table E0-E12 tiered, wave238
  table (4 seats, parent chain), point legs (6176 / 1228 / 677 / 172 / 849 s),
  >=5 dated sources, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below before the RESULT line.

## Question

Seat git20's fill10 row t_261212214636b7175c (the wave228 study) posted
SEEN+READY at 23:29:32Z and flipped done at 23:43:41Z in wave238. Which chain
legs are repo-provable, how long was READY->LANDED, was it first-try or FIX
rounds, where did the pre-READY 87.9% actually sit, and what should the fleet do
first?

Answer in its own terms: READY->done is a point 849 s = READY->squash 677 s +
squash->flip 172 s (with the fused SEEN/READY relay bound, E6/E11); of
filed->done 7025 s, 6176 s (87.9%) is pre-READY, and the payload's wall freeze
splits that into 4948 s filed->finished-content (70.4%) and 1228 s
finished->READY (17.5%) — so the finish-to-READY tail, not the writing, is the
only pre-READY sub-leg a process fix can still reach; git20 is position 2/4 in
wave238 with lag 172 s, ordinary inside the falling 188 s -> 155 s band whose
cause is the -33 s span difference (flip span 8 s minus squash span 41 s); and
there is no FIX or BURST round in evidence — first-try in the bounded sense (F5).

## Evidence table — audited row t_261212214636b7175c

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | This file | `studies/git20-wave238-landing-1212.md` absent; `git log --all -- <slug>` -> 0 lines | M | no stand-down (Done-when 0) | — |
| E1 | Filing | 2026-12-12T21:46:36Z (row-id digits `261212214636`) | D | the row existed from that instant; 154 s after the wave228 probe 21:44:02Z and 193 s after the wave228 last flip 21:43:23Z (payload lines 4-6, tier P/B there) | when git20 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no second relayed for git20 in this brief and no carrier in this clone (board not in clone, `.gitignore:8`; `notes_of` drops `at`, `burst/supervisor.py:102-106`) | NIC | the chain grammar exists in code (404 note `:474`, returned `nobrief`) | any of those seconds for this row; whether a BURST note was ever posted hub-side |
| E3 | Payload identity | `studies/git20-wave228-landing-1212.md`, subject kind SL-GOAL study `git20-wave228-landing-1212` [fill10], seat git20 (squash subject, E5) | M | what landed for seat git20 | the builder's pre-squash bytes beyond the HEAD blob (E5) |
| E4 | SEEN + READY at / sha | 23:29:32Z, sha `765dbad5c5a9` | B (at/sha) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py` SEEN/READY writers, sha from `git rev-parse HEAD`); same-second posting is the code's normal shape | the builder tip's bytes: `git cat-file 765dbad5c5a9` is fatal here; the branch is gone. The payload's own READY line names a distinct content commit `f8d3040f4df976c1e1dfe43b4c802430591ef7ed` (`studies/git20-wave228-landing-1212.md:449-452`), also not cat-file-able here — two shas, content vs branch tip, both dead pointers after landing |
| E5 | Landed squash | `ccbab941908184da89066c0785e43ebbd89bca41`, parent `44418ea9d0c0ee0b0e80de3557733d83904a1fd3` (git11), tree `2fa49acf5e23d5c4ef477e2955e574d1c8de1de0`, committer 2026-12-12T18:40:49-05:00 = 23:40:49Z, 1 file +456 -0; `git log --all --grep=t_261212214636b7175c` -> exactly 1 commit; path log -> 1 create; HEAD blob `a8303200c3ee…` | M (log header / blob at HEAD) | the row's payload, parent-chain position, and single file; exactly one landing squash names this row id | equality of the squash blob against the builder's pre-squash blob: direct `rev-parse <hash>:<path>` is fatal in this clone this run (measured), so only the HEAD blob is re-derived here |
| E6 | LANDED note / done_at | sha `ccbab94`, at 23:43:41Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 172 s | any hub note second beyond the relayed `done_at`; the separate SEEN vs READY seconds (relay is fused, so READY->done 849 s is a point iff the relay names READY, else an upper bound) |
| E7 | Payload self-stated freezes | wall freeze 2026-12-12T23:09:04Z; frozen HEAD `d419ab76626c…` committer 2026-12-12T17:26:07-05:00 = 22:26:07Z (payload lines 24-28) | F (wall) / M (frozen sha+date re-measured this run) | finished-content existed by 23:09:04Z; finished->READY = 1228 s, finished->squash = 1905 s, finished->done = 2077 s | that nothing changed after the wall freeze — the payload's READY/check commits post-date it by construction |
| E8 | First-try / FIX | exactly 1 squash names the row (E5); path log = 1 create; this brief relays no FIX and no BURST for git20 allocation | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX/BURST note with no git trace and no relay; zero pre-READY attempts hub-side |
| E9 | Wave frame | flips 23:43:38Z-23:43:46Z; probes 2026-12-12T23:53:06Z / 23:55:22Z OPEN=0; scoped landed >=1014 (cycle238) | B | git20's flip at 23:43:41Z sits inside the 8 s flip window, position 2/4 | a complete wave census beyond the 4 allocated seats |
| E10 | Payload row-id spelling | `t_261212214636b7175c` spelled correctly at payload lines 4, 176, 376, 449 (grep count 4, this run); squash subject agrees | M | no payload-internal row mismatch on this row (contrast E10/F4 in `studies/git38-wave238-landing-1212.md`, where git38's wave216 payload misspelled its row twice) | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->finished 4948 s; finished->READY 1228 s; filed->READY 6176 s; READY->squash 677 s; squash->done 172 s; READY->done 849 s; filed->done 7025 s | D on B/M/F clocks | every leg point-valued (shares: 70.4% / 17.5% / 87.9% / 9.6% / 2.4% / 12.1% / 100%) | the split of filed->finished into claim/queue/work (NIC, E2) |
| E12 | Refill leg (this fill4d row) | done 23:43:41Z -> probe 23:53:06Z (565 s, OPEN=0) -> probe 2026-12-12T23:55:22Z (701 s, OPEN=0) -> this row filed 2026-12-12T23:57:45Z (D) = 844 s after done, 143 s after probe 2 | B + D | the fill4d wave was filed 143 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave238 allocated seats (4 commits, one parent chain)

Tier M squash stamps (sibling-measured, `studies/git38-wave238-landing-1212.md:110-115`),
tier B READY/done seconds from this brief, tier D filing from row-id digits. Parent
chain consecutive: `90fa338` -> git11 `44418ea` -> git20 `ccbab94` -> git38
`b1769a5` -> git13 `2136e28`. These four are the allocated zeroed seats, not a
claimed complete wave census.

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git11 | `44418ea9d0c0` | 23:40:30Z | 23:28:23Z | 23:43:38Z | 188 | 915 |
| 2 | git20 | `ccbab9419081` | 23:40:49Z | 23:29:32Z | 23:43:41Z | 172 | 849 |
| 3 | git38 | `b1769a5` | 23:40:58Z | 23:32:19Z | 23:43:43Z | 165 | 684 |
| 4 | git13 | `2136e2878466` | 23:41:11Z | 23:37:09Z | 23:43:46Z | 155 | 397 |

Derived wave numbers (stdlib `datetime`, recomputed this run): squash span **41 s**
(23:40:30Z-23:41:11Z), flip span **8 s** (23:43:38Z-23:43:46Z), span difference
**-33 s**; READY span 526 s collapses into the 8 s flip window, and READY order
(23:28:23Z, 23:29:32Z, 23:32:19Z, 23:37:09Z) is flip order (4/4, no inversions).
git20's lag 172 s is position 2/4 in a strictly falling ladder — arithmetic of the
-33 s span difference, not a seat-speed reading.

## Findings

**F1 — The pre-READY leg is 87.9% of this row's life, and the payload's own wall
freeze is what lets it be split.** filed->READY 6176 s of filed->done 7025 s
(87.9%) matches the subject payload's own cohort finding (90.23% pre-READY for its
subject row, `studies/git20-wave228-landing-1212.md:196`). But the payload
self-states finished content at 23:09:04Z (E7), so the lump splits into
filed->finished 4948 s (70.4%, claim/queue/work — NIC inside) and finished->READY
1228 s (17.5%: suite run, commits, push, SEEN+READY posting). A latency headline
quoting only "87.9% pre-READY" points the fleet at the writing leg, which is
mostly gone by the wall freeze; the reachable tail is the 1228 s after it.

**F2 — READY->done 849 s is a queue point, not a lander speed.** READY->squash
677 s (79.7% of the leg) is the wait for the lander's sweep to reach this row in
parent-chain order; squash->flip 172 s is the lander's own tail. Quoting 172 s as
"the wait" (the squash-clock trap the wave228 payload named, F4 there) would
understate this row's wait 4.9x (849/172). The leg identity closes exactly:
677 + 172 = 849 (E11), with the fused-relay bound of E6 stated, never blended.

**F3 — Wave238 lags fall because flips compress.** READY span 526 s -> squash span
41 s -> flip span 8 s; span difference -33 s. With flips compressed into 8 s,
squash->flip offsets must fall 188 s -> 155 s across the four seats by
construction. git20's 172 s (position 2) is that arithmetic, and READY order ==
flip order (4/4) shows the queue drains in arrival order, so earlier READY waits
longer (915 s) and later READY waits less (397 s) without any seat being faster.

**F4 — Two builder shas, both dead after landing; the squash is the only live
pointer.** The brief's READY sha `765dbad5c5a9` and the payload's content commit
`f8d3040f…` are distinct (content commit vs branch tip after the READY-record
commit, per the payload's own READY line) and neither is cat-file-able in this
clone now (E4). The gate's READY-sha prefix-match was checkable only while the
burst branch lived; post-landing audits verify by squash + HEAD blob instead.
Briefs should keep relaying both shas labelled, as this one relays the READY sha.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence, no BURST
relayed.** Exactly one squash names this row (E5/E8), the payload lands as a
single create, and this brief names no FIX or BURST for the git20 allocation —
contrast git38's rc1/rc125 stall in the same wave. The honest grade is bounded:
"no FIX/BURST in evidence (git + brief relay)", never unqualified "first-try",
because hub-side notes are NIC (E2) and a pre-READY attempt with no trace cannot
be excluded.

**F6 — The landed payload spells its own row correctly, every time.** All 4
occurrences of `t_261212214636b7175c` in the wave228 payload (header, E0, source
S1, READY line) match the squash subject (E10) — the cheap grep git38's file
recommends would have passed here. The gate reads hub notes, not payload text, so
this correctness is builder hygiene, not gate enforcement; it is worth recording
because the same-wave sibling payload failed exactly this check twice.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule split a lump into point legs), **C2** replayability (a second reader derives
the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already
has), **C4** no invented data (NIC named, never filled).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split filed->READY at the payload wall freeze on every study row — filed->finished vs finished->READY vs READY->done: here 4948 s / 1228 s / 849 s, so the reachable tail (17.5%) is never again hidden inside an 87.9% lump.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the span difference (flip span minus squash span) before any lag comparison: wave238 is -33 s (8 s - 41 s), so the 188 s -> 155 s fall is arithmetic and git20's 172 s is position, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Relay SEEN and READY seconds separately (not fused) plus both shas labelled (content commit vs READY tip): it turns the <=849 s bound into a point and keeps F4's two dead pointers distinguishable.** | 5 | 4 | 4 | 5 | **18** |
| 4 | **Grep the payload header and READY stanza row id against the branch name before posting READY: this payload passes 4/4 (E10); git38's wave216 payload failed it twice and the gate cannot see payload text.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Grade landings in the bounded form — "FIX/BURST rounds: none in evidence (git + relay)" with carriers named — never bare "first-try" while hub notes are NIC.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20, tie with rule 2 broken by order of action) — DO THIS
FIRST: split filed->READY at the wall freeze.** Rule 2 is equally true but is a
reading discipline for reports already written; rule 1 changes what the next
study row records while it is still cheap to record (one self-stated freeze line
the payload already carries). Rule 3 lands next: the fused relay is the only
reason READY->done carries a bound at all. Rules 4-5 are hygiene that costs one
grep and one honest adjective.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill4d brief (row t_261212235745d21a53): git20 done 23:43:41Z, SEEN+READY 23:29:32Z sha `765dbad5c5a9`, four allocations with READY seconds/shas, flips 23:43:38Z-23:43:46Z, probes 23:53:06Z/23:55:22Z OPEN=0, scoped landed >=1014 (cycle238) | 2026-12-12 | tool (60d) | E4/E6/E9/E12; F2, F4, F5 |
| S2 | git replay this session at HEAD `515968e`: squash header via `git log -- <path>` (`ccbab9419081`, parent `44418ea9d0c0`, tree `2fa49acf`, committer 2026-12-12T18:40:49-05:00 = 23:40:49Z, 1 file +456), path log 1 create, HEAD blob `a8303200c3ee…`, `--all --grep` = 1 commit, builder/content shas not cat-file-able, direct squash `<hash>:<path>` rev-parse fatal | 2026-12-12 | tool (60d) | E3/E5/E8; F4, F5 |
| S3 | the audited row's own landed payload — `studies/git20-wave228-landing-1212.md` (squash `ccbab94`, 2026-12-12): header lines 4-6, wall freeze 23:09:04Z and frozen HEAD `d419ab7` lines 24-28, pre-READY share line 196, READY/content-sha lines 449-452, row-id occurrences lines 4/176/376/449 | 2026-12-12 | method (2y) | E1/E7/E10; F1, F4, F6 |
| S4 | same-wave sibling audit — `studies/git38-wave238-landing-1212.md` (2026-12-12): wave238 table lines 110-121, span-difference arithmetic, its E10 payload row-id mismatch (contrast case) | 2026-12-12 | method (2y) | wave table; F3, F6 |
| S5 | seat chain before it — `studies/git20-wave216b-landing-1212.md` (2026-12-12) via S3's lines 130-136: finished->squash convention and per-wave band-direction rule reused here | 2026-12-12 | method (2y) | tier/Freeze form; F1 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` re-read this session: `notes_of` drops `at` `:102-106`, 404 BURST note `:473-476`, SEEN/READY writers after green pytest `:537-538` | 2026-12-12 | tool (60d) | E2/E4; F5 |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()` `:110-142`: newest READY decides, SEEN before it, no FIX after it (`:137`), READY sha must prefix-match branch head (`:142`) | 2026-12-12 | tool (60d) | E8; F5 |
| S8 | method: READY->LANDED bounds discipline — `studies/git20-wave228-landing-1212.md:201-212` relayed-point-vs-bound grading (2026-12-12), same family as `studies/ready-to-landed-latency-1210.md` (2026-12-10) | 2026-12-12 | method (2y) | E6/E11; F2 |
| S9 | method: row-id decode convention — `tests/test_fill23_claim_to_land_1210.py:147` (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC (via S3 line 157-158) | 2026-12-11 | method (2y) | E1/E11/E12 |
| S10 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py:1-8` (2026-12-12) | 2026-12-12 | tool (60d) | source classing; CHECK |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share and span above | 2026-12-12 | proven math | E11/E12; wave table |

Dated tally: S1-S10 = 10 dated sources (S11 proven math not counted toward the 5),
every tool source inside the 60-day threshold at the 2026-12-12 reference date; no
number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave238-landing-1212.md` -> **27** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave238-landing-1212.md` -> exit 0, `dated=20`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, checker sub-agent run this session, 171.28 s; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261212235745d21a53`; sha `5465943964cdf7c25daa1245346b4745a001fb2c` — the commit that first added this file alone (one file +249 lines). The brief CHECK, freshness tool and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **27** >= 5 required; freshness exit 0 `dated=20` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git20-wave238-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).
