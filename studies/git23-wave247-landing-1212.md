# git23 wave247 landing 1212: auditing my own fill20 row t_2612130039351fe81a — filed 2026-12-13T00:39:35Z (row-id decode), SEEN+READY 01:28:11Z, LANDED squash `9659ca4fbc18` 2026-12-13T01:41:29Z, done 01:45:04Z — first-try as relayed (no FIX on any of the 21 allocation lines), READY->done 1013 s (5th-shortest of 21, tied), READY->squash 798 s (78.8% of READY->done), filed->READY 2916 s = 74.2% of filing->done 3929 s

Study date: 2026-12-12
Seat: git23 · Audited row: t_2612130039351fe81a (fill20 SL-GOAL study; its landed payload is
`studies/git23-wave241-landing-1212.md`, 1 file) · This (fill21) row: t_261213015205048f74
Slug: `git23-wave247-landing-1212.md` · File: `studies/git23-wave247-landing-1212.md`

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git23-wave247-landing-1212.md` -> ABSENT before this row's first write;
`studies/*wave247*` -> 0 files. No other row landed this slug first, so nothing is stood
down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill21 brief (cycle247 replacements); the burst_lander
  swept READY rows done 01:44:18Z-01:45:19Z, zeroing the twenty-one allocated seats, leader
  probes 01:46:06Z and 01:48:55Z each OPEN=0, scoped landed >=1074 (cycle247). This worktree
  branch is `burst/t_261213015205048f74` at HEAD `325df5331888150e7be391e2b932b7100c932c67`
  (tier M).
- Repo freeze (tier M): HEAD `325df53` (above); the audited squash `9659ca4fbc18` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:04:21Z (`date -u`, read this session before the
  first edit to this file; the fleet study date stays 2026-12-12 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC).
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (`tools/` holds
`study_freshness_check.py` only, measured this run), so this 5-part note ships inside the
row's only file, as in `studies/git23-wave241-landing-1212.md:36-38`.

- ASKS: audit my own just-landed fill20 row t_2612130039351fe81a (brief chain: SEEN+READY
  2026-12-13T01:28:11Z -> LANDED squash `9659ca4fbc18`, done 01:45:04Z): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, then >=5 dated
  sources + ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (git23 wave241, same tiered-table form) instead
  of rebuilding the method. What is new here: where wave241's audited row was the
  allocation's only FIX-round row, this row's brief relays no FIX on any of the 21 lines,
  so the audit must grade first-try as a bounded negative (tier B) and prove the landed
  payload is single-file in git (M), then split READY->done at the squash second.
- DATA: (a) brief clocks (B): SEEN+READY 01:28:11Z, done 01:45:04Z, probes
  01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074 cycle247; (b) measured in this clone
  (M): squash `9659ca4fbc18` (parent `18dd16a3815c`, author == committer, both
  2026-12-12T20:41:29-05:00 = 2026-12-13T01:41:29Z, 1 file +241 -0), blob at the squash ==
  blob at HEAD (`f53bcbadf1b1`) for the payload, ancestor exit 0, builder sha
  `b2a2a53a8187` (stated in-tree at `studies/git23-wave241-landing-1212.md:235`) absent
  here (`git cat-file` fatal); (c) the 20 sibling allocations' SEEN+READY/done seconds
  from the same brief for the wave247 band.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) leg decomposition (filed / READY / squash / done); (4) wave247 position of the 21
  allocated seats by done_at and READY->done; (5) first-try graded as a bounded negative;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E10 tiered, every leg
  point-valued from relayed or measured clocks, first-try graded in bounded form,
  8 counted dated sources, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My fill20 row t_2612130039351fe81a went SEEN+READY -> LANDED in the wave247 sweep. What does
its note chain prove, where did its 3929 s of life actually go, was it first-try, and what
should the fleet do first?

Answer in its own terms: first-try as relayed — no allocation line in this brief relays a
FIX for any seat, and git23's SEEN and READY share one second (01:28:11Z), the code's normal
same-second shape (`burst/supervisor.py:537-538`); the landed payload is single-file in git
(tier M); READY->done is 1013 s, 5th-shortest of the 21 (tied with git26), but 798 s of it
(78.8%) is READY->squash lander wait; and the longest leg of the row's life is neither work
nor landing but filing->READY, 2916 s = 74.2% of 3929 s.

## Evidence table — audited row t_2612130039351fe81a

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:39:35Z (row-id digits `261213003935`) | D | the row existed from that instant | when git23 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | not relayed by the fill21 brief for this row | B-negative | the brief gives this seat no claim-side clocks, so none are quoted | any claim/pulse second (NIC: brief silent, hub notes absent here) |
| E3 | SEEN + READY at / by / sha | 2026-12-13T01:28:11Z, both notes that second; READY sha not relayed | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, READY sha = branch head at `:538`); same-second posting is the code's normal shape | the READY note's sha text (NIC: brief relays none) |
| E4 | FIX rounds | none relayed for git23 or any of the 21 allocation lines | B-negative | as relayed, the row landed on its first READY (first-try, bounded) | that a FIX with no brief trace never existed (hub notes are not in this clone) |
| E5 | Builder tip | sha `b2a2a53a81874ee390532a478ad92953e2fbea68` stated in-tree (`studies/git23-wave241-landing-1212.md:235`); `git cat-file` fatal here | M (statement) + M-negative (object) | the landed file itself names its builder tip; that object is not resolvable in this clone | equality of the builder tip against the landed squash (builder bytes NIC) |
| E6 | Landed squash | `9659ca4fbc1818acdaf12d16a8f754712babbf02`, parent `18dd16a3815cd1f8d1a44982489054806fec4993`, author == committer, both 2026-12-12T20:41:29-05:00 = 2026-12-13T01:41:29Z, 1 file +241 -0 (`studies/git23-wave241-landing-1212.md`) | M | the payload, its single file and its landing instant; exactly one commit in `--all` names this row id | the pre-squash builder bytes (E5, NIC) |
| E7 | Squash equivalence | blob `f53bcbadf1b1` at `9659ca4fbc18` == blob at HEAD for the payload; ancestor exit 0 | M | the lander squashed exactly one FILES path and nothing after it changed the payload | equality against the builder's pre-squash bytes (NIC) |
| E8 | LANDED note / done_at | sha `9659ca4fbc18`, done 2026-12-13T01:45:04Z, 215 s after the squash commit | B (+M for sha) | the row left the seat at this instant; squash->done = 215 s | any hub note second beyond the relayed `done_at` |
| E9 | Leg latencies | filing->READY 2916 s; READY->squash 798 s; squash->done 215 s; READY->done 1013 s; filing->done 3929 s (1h05m29s) | B + D + M | every leg a point value; READY->squash = 78.8% of READY->done; filing->READY = 74.2% of the life | the split of filing->READY into claim/wait/work (NIC, E2) |
| E10 | Refill leg (this fill21 row) | done 01:45:04Z -> probe 01:46:06Z (62 s, OPEN=0) -> probe 01:48:55Z (231 s, OPEN=0) -> this row filed 2026-12-13T01:52:05Z (D) = 421 s after done, 190 s after probe 2 | B + D | the fill21 wave was filed 190 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave247 allocated seats (21, by done_at)

Tier B SEEN+READY/done seconds from this brief, tier M squash stamp for git23 only, tier D
filing. READY->done recomputed this run (stdlib `datetime`). These twenty-one are the
allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | SEEN+READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git22 | 01:25:34Z | 01:44:18Z | 1124 |
| 2 | git20 | 01:26:09Z | 01:44:20Z | 1091 |
| 3 | git9 | 01:26:09Z | 01:44:23Z | 1094 |
| 4 | git13 | 01:26:15Z | 01:44:27Z | 1092 |
| 5 | git19 | 01:26:20Z | 01:44:30Z | 1090 |
| 6 | git16 | 01:26:42Z | 01:44:33Z | 1071 |
| 7 | git10 | 01:26:56Z | 01:44:37Z | 1061 |
| 8 | git42 | 01:27:10Z | 01:44:39Z | 1049 |
| 9 | git35 | 01:27:22Z | 01:44:41Z | 1039 |
| 10 | git11 | 01:27:24Z | 01:44:44Z | 1040 |
| 11 | git8 | 01:27:25Z | 01:44:47Z | 1042 |
| 12 | git14 | 01:27:41Z | 01:44:50Z | 1029 |
| 13 | git33 | 01:27:46Z | 01:44:53Z | 1027 |
| 14 | git49 | 01:27:56Z | 01:44:58Z | 1022 |
| 15 | git15 | 01:28:04Z | 01:45:02Z | 1018 |
| 16 | git23 | 01:28:11Z | 01:45:04Z | 1013 |
| 17 | git26 | 01:28:15Z | 01:45:08Z | 1013 |
| 18 | git17 | 01:28:33Z | 01:45:11Z | 998 |
| 19 | git12 | 01:28:45Z | 01:45:14Z | 989 |
| 20 | git24 | 01:28:47Z | 01:45:16Z | 989 |
| 21 | git30 | 01:28:52Z | 01:45:19Z | 987 |

Derived wave numbers (all recomputed this run): done span **61 s** (01:44:18Z-01:45:19Z);
READY seconds spread **198 s** (01:25:34Z-01:28:52Z); READY->done range **987-1124 s**,
median 1039 s. Git23's 1013 s is tied-5th-shortest of the 21 (with git26) yet its done_at is
16th of 21: done flips compress into the 61 s sweep window while READY seconds spread over
198 s, so done_at order measures the flip posting, not the seat. Git23's squash sits 5 s
behind git15's in the lander chain (parent `18dd16a3815c`, 2026-12-13T01:41:24Z, tier M):
squashes were committed in rapid sequence at 01:41Z, then done flips posted in the window
above, which is why every seat's READY->done lands in one 137 s band regardless of when its
READY posted. No allocated brief line relays a FIX; git23 is first-try as relayed, joining
all 20 siblings (tier B bounded negative: a sibling FIX with no brief trace would not show).

## Findings

**F1 — First-try as relayed, and the landed payload is FILES-clean in git.** One READY second
(01:28:11Z), no FIX relayed (E3/E4), and the squash diff is the single study file (E6/E7):
the seat landed on its first READY with nothing outside FILES. The bound matters: "no FIX"
is tier B (the brief's silence), while "payload is one file" is tier M. Grading this row
bare "first-try (proven)" would overstate the B leg; grading it merely "landed" would hide
that the brief chain is FIX-free for all 21 seats.

**F2 — READY->done 1013 s is mostly lander wait, not seat work.** READY->squash (798 s,
78.8%) + squash->done (215 s) compose the headline latency; the seat's own work ended at the
READY second by construction (`burst/supervisor.py:538` posts READY at the branch head).
Quoting 1013 s as seat speed misattributes four-fifths of it to the wrong actor — a landed
row's READY leg measures the lander queue and the sweep batching (F3), nothing about the
builder.

**F3 — The sweep compresses every seat into one band; rank by latency, not by done_at.**
READY seconds span 198 s and done seconds span 61 s, so READY->done collapses to 987-1124 s
for seats that READYed minutes apart. Git23 reads 16th by done_at and tied-5th by latency;
both numbers are mechanical consequences of the 01:41Z squash chain (5 s spacing, tier M)
followed by the 61 s flip window. Any league table of seats built on done_at order alone is
reading the sweep, not the fleet.

**F4 — The longest leg is filing->READY (2916 s, 74.2%), and it is the least instrumented.**
Nearly three-quarters of this row's life elapsed before its READY second, yet the brief
relays no claim, BURST-404, BRIEF-MIRROR or AGENT-PULSE clocks for this row (E2, NIC), so
the leg cannot be split into claim wait vs work from fleet evidence. Wave241's git23 row had
the same shape at larger scale (RED->pulse 3981 s, 62.8%, `studies/git23-wave241-landing-1212.md`
F2). Two consecutive git23 audits now show the pre-READY leg dominating the life while
carrying the fewest relayed clocks: the instrumented leg is the small one.

**F5 — The payload itself is the minimal delta.** One file added (+241 lines at the squash),
blob unchanged to HEAD (E7), and the file it added is this seat's own prior audit
(`studies/git23-wave241-landing-1212.md`) — the chain of audits is self-grounding: this study
cites the landed file whose landing it audits, and that file's E5-equivalent cell already
recorded the builder-sha resolvability rule this study re-measures (E5 here).

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth (does the
rule remove a measured leg or a measured misattribution), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split every landed row's READY->done at the squash second — READY->squash (798 s here, 78.8%) and squash->done (215 s) quoted separately — because the seat's work ends at READY (`burst/supervisor.py:538`) and the first leg is lander-queue time, not builder speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Grade first-try in bounded form — "first-try as relayed (B, no FIX on the allocation lines) / payload single-file (M)" — never bare "first-try", so a brief-silent FIX cannot harden into a proven negative downstream.** | 4 | 5 | 5 | 5 | **19** |
| 3 | **Quote the longest-leg share beside every row latency (filing->READY 74.2% here): it is the leg a READY->done headline hides, and at this seat it has dominated two audits running (74.2%, then 62.8% in wave241).** | 4 | 4 | 5 | 4 | **17** |
| 4 | **Never rank seats by done_at order in a sweep (git23: 16th by done_at, tied-5th by READY->done): the 61 s flip window against a 198 s READY spread makes done_at a sweep artefact.** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Relay claim-side clocks (claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE) on allocation lines as routinely as READY/done: without them the dominant leg (E9, 2916 s) stays NIC and un-improvable.** | 3 | 5 | 3 | 5 | **16** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote READY->squash and squash->done separately on
every landing audit, because 78.8% of this row's headline latency is lander wait and no
seat-speed conclusion survives without the split.** Rule 2 lands next: it keeps this row's
first-try verdict honest in both directions (B negative, M payload). Rule 4 prevents the
done_at league-table error this wave invites. Rule 3 keeps the 74.2% pre-READY leg visible
next to every latency headline. Rule 5 names the instrumentation gap that F4 measures.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill21 brief (row t_261213015205048f74): git23 allocation line (SEEN+READY 01:28:11Z, done 01:45:04Z), 20 sibling allocations with READY/done seconds, probes 01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074 (cycle247) | 2026-12-13 | tool (60d) | E2-E4, E8-E10; wave table; F1-F4 |
| S2 | git replay this session at HEAD `325df53`: squash `9659ca4fbc1818acdaf12d16a8f754712babbf02` (parent `18dd16a3815c`, author == committer 2026-12-12T20:41:29-05:00, 1 file +241 -0), blob `f53bcbadf1b1` == HEAD blob, ancestor exit 0, builder sha `b2a2a53a8187` fatal | 2026-12-13 | tool (60d) | E5-E8; F1, F3, F5 |
| S3 | tool: landed payload — `studies/git23-wave241-landing-1212.md` at squash `9659ca4fbc18` and at HEAD (241 lines, blob `f53bcbadf1b1`), builder-sha statement at `:235` | 2026-12-13 | tool (60d) | E5, E7; F5 |
| S4 | tool: burst supervisor note writers — `burst/supervisor.py:537-538` SEEN then READY-with-sha (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E3; F2 |
| S5 | tool: lander gate — `superleader/land_gate.py` `decide()` newest-READY-decides and FIX-after-READY hold (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E4; F1 |
| S6 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S7 | method: FILES-acceptance census — `studies/files-section-acceptance-1210.md` (last touch `caf53db`, 2026-12-10): dirty-tree staging cause named for outside-FILES FIXes | 2026-12-10 | method (2y) | E4 context; F1 |
| S8 | method: seat precedent — `studies/git23-wave241-landing-1212.md` F2/F4 (2026-12-12): pre-READY leg dominance and tiered evidence form reused here | 2026-12-12 | method (2y) | F4, F5; form |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share and rank above | 2026-12-13 | proven math | E9, E10; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every tool
source inside the 60-day threshold at the 2026-12-12 reference date; no number above rests
on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave247-landing-1212.md` -> **25** (>= 5, Done-when 1; measured this session and by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave247-landing-1212.md` -> exit 0, `dated=16 oldest=2026-12-09 reference=2026-12-12`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, in 173.09 s; ran by the checker sub-agent. This study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213015205048f74`; sha `8a1d5f5627ec8d607a1956f56813f5af42814d12` — the commit that first added this file alone (one file +229 lines). The brief CHECK, freshness and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **25** >= 5 required; freshness exit 0 `dated=16` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git23-wave247-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
