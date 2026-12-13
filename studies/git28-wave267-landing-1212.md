# git28 wave267 landing 1212: auditing my own fill22c row t_261213054427fb6f98 — filed 2026-12-13T05:44:27Z (D), SEEN+READY 2026-12-13T05:58:59Z (B, +872 s, passes decode), landed squash `5ed311c` 2026-12-13T06:25:40Z (M), done 2026-12-13T06:28:43Z (B); READY->squash 1601 s and READY->done 1784 s as points (unlike the pre-filed clock this seat audited in wave263), position 4/11 on both squash and done clocks, span difference -19 s, and the wave267 relay census is 8/11 passing decode with 2 predecessor copies (git37, git47) and 1 omission (git12)

Study date: 2026-12-13
Seat: git28 · Audited row: t_261213054427fb6f98 (fill22c, cycle263
replacement; its payload is `studies/git28-wave263-landing-1212.md`,
1 file +345) · This (fill11b, cycle267) row: t_261213063844fd9060
Slug: `git28-wave267-landing-1212.md` · File: `studies/git28-wave267-landing-1212.md`
Vehicle landed by the audited row: `studies/git28-wave263-landing-1212.md`
(landed squash `5ed311c1ca90f068e2900276afb28cdb1a2b6b64`, 1 file +345, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git28-wave267-landing-1212.md` -> No such file or directory
before this row's first write; glob `studies/*wave267*` -> no files; no
wave267 study exists in `studies/` in this checkout (982 entries counted
this run). No row landed this slug first, so nothing is stood down and
this file is written. This row's brief was readable in the task text, so
no BRIEF-MIRROR wait applied. The pre-existing unstaged `opencode.json`
harness edit (present in `git status` before this row's first edit) is
not row work, is not staged, and is not committed here.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill11b brief (cycle267
  replacements); burst_lander landed git rows with `done_at`
  2026-12-13T06:28:35Z-06:29:03Z zeroing eleven seats (git11, git12,
  git24, git26, git28, git29, git34, git37, git41, git44, git47), leader
  probes 2026-12-13T06:33:33Z and 2026-12-13T06:36:02Z identical zero-set
  (OPEN=0 each), scoped landed >=1318 (cycle267). This worktree branch is
  `burst/t_261213063844fd9060` at HEAD
  `9a5f64274a4fed10faae40a355afdd5c2bf8d993`, committer stamp
  2026-12-13T01:46:33-05:00 = 2026-12-13T06:46:33Z, subject "Feed: 5
  planned briefs filed as board rows, 1 dropped" (tier M, read this run).
- Repo freeze (tier M): HEAD `9a5f6427` (above); the audited squash
  `5ed311c` is an ancestor of HEAD (`git merge-base --is-ancestor`
  exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T06:49:05Z (`date -u`, read
  this session before the first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B):
  the brief relays clock times, not dates. Dates pin by bracketing:
  git28's audited filing 2026-12-13T05:44:27Z (D) precedes its squash
  2026-12-13T06:25:40Z (M), and done 06:28:43Z falls between squash and
  the probes on the same UTC date, so done and SEEN+READY are
  2026-12-13. The allocated 11 done seconds span 28 s
  (06:28:35Z-06:29:03Z); the brief header window is the same interval,
  no discrepancy to smooth.

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run;
hub note instants are not in this clone — `notes_of` drops `at`,
`burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** =
quoted by a landed file in this clone. **NIC** = not in clone, named and
never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this
run: `ls` exit 2, and `tools/` holds only `study_freshness_check.py`),
so this 5-part note ships inside the row's only file, as in
`studies/git28-wave263-landing-1212.md:58-64` lineage. No claim is made
that the named door test passes. This row adds one markdown file and no
code, so no new test is written for it; the brief CHECK, the freshness
tool and the full suite (via the checker sub-agent) are its tests.

- ASKS: audit my own just-landed fill22c row t_261213054427fb6f98
  (brief: SEEN+READY 05:58:59Z, done 06:28:43Z; its payload is the
  wave263 study): its note chain claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, the READY->LANDED latency, first-try or FIX rounds, its place
  in the eleven-seat wave267 drain, then >=5 dated sources and a ranked
  fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave259b payload ->
  wave263 payload -> this file) rather than rebuilding it, and carry
  the wave263 filing-check forward. What is new here: (a) unlike wave263,
  this seat's relayed READY 05:58:59Z is post-filing (+872 s over the
  D-decoded filing 05:44:27Z), so READY->squash 1601 s and
  READY->done 1784 s are point values, not a bracket; (b) the wave267
  relay census over all 11 allocation lines is 8 passing decode, 2
  pre-filed predecessor copies (git37 05:16:43Z / -3449 s, git47
  05:16:19Z / -3487 s, both traceable at tier P to their wave266
  subjects' READY seconds), and 1 omission (git12, no second relayed);
  (c) the 11-squash train spans 47 s and the done span 28 s (span
  difference -19 s), order preserved 11/11, in two parent segments
  (7+4); (d) the five fill22c rows share a ~1600 s READY->squash queue
  (their squashes land inside 9 s), so that leg is sweep timing, not
  seat speed.
- DATA: (a) brief clocks (B): audited row SEEN+READY 05:58:59Z, done
  06:28:43Z `[fill22c]`; the other 10 allocations' done seconds and
  READY/SEEN seconds tabled below (git12 relays none; git37 also
  relays sha `2bdcc9adc5e1`); sweep window 06:28:35Z-06:29:03Z; probes
  06:33:33Z/06:36:02Z OPEN=0; scoped landed >=1318 cycle267; (b)
  measured in this clone (M): landed squash `5ed311c1` (parent
  `20ba0900d9e2`, author == committer, both
  2026-12-13T01:25:40-05:00 = 2026-12-13T06:25:40Z, 1 file +345), blob
  `bf288a93b539` at `5ed311c` == blob at HEAD, ancestor exit 0, exactly
  1 `--all --grep` hit for the row and for each of the other 10
  allocated rows (11/11), all 11 squash stamps and parent links read
  the same way, the payload's P-quoted builder sha `8e1065fc...`
  absent as an object (exit 128) and git37's relayed `2bdcc9adc5e1`
  likewise (exit 128); (c) code form: `burst/supervisor.py:102-106`
  `notes_of` drops `at`, `:36` `STALL_S`, `:537-538` SEEN/READY
  `hub.note` pair; `superleader/land_gate.py:110` `decide()`, `:137`
  FIX-after-READY hold.
- PLAN: (1) stand-down check (done first); (2) filing-decode check on
  every allocation before any READY arithmetic; (3) replay the audited
  squash and the 10 sibling allocated squashes (resolve, parent chain,
  stat, blob equality, single-hit negative for FIX); (4) census all 11
  wave267 allocation lines for relayed seconds/shas and test each
  against its D-decoded filing; (5) evidence table tiered cell by
  cell; (6) cohort table with segments, spans and lags; (7) sources;
  (8) ranked lessons; (9) CHECK, freshness and suite via the checker
  sub-agent; (10) commit only this file.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered,
  cohort table (11 seats, two parent segments 7+4, squash span 47 s,
  done span 28 s, span difference -19 s, order preserved 11/11),
  point legs for git28 (filed->READY 872 s, READY->squash 1601 s,
  squash->done 183 s, filed->done 2656 s) with the 2 invalid and 1
  omitted cohort READY legs bracketed, FIX verdict bounded, >=5
  dated sources (proven math not counted), ranked conclusion
  (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill22c row t_261213054427fb6f98 (the wave263 study payload) flipped
done at 06:28:43Z in the cycle267 sweep that zeroed eleven seats, with
SEEN+READY relayed at 05:58:59Z. What does its note chain prove, what
is the READY->LANDED latency, was it first-try or FIX rounds, where
did it sit in the eleven-seat drain, and what should the fleet do
first?

Answer in its own terms: filed->READY 872 s, READY->squash 1601 s and
squash->done 183 s are all point values (filed->done 2656 s), because
the relayed READY second passes the filing check this seat's wave263
audit failed — 05:58:59Z is +872 s after the D-decoded filing
05:44:27Z. Position is 4 of 11 on both squash and done clocks, inside
a cohort whose 47 s squash span compresses to a 28 s done span (span
difference -19 s, order equal at 11/11). There is no FIX round relayed
in the brief and exactly one landed squash names this row in this
clone — the bounded first-try form (F5). Fleet-wide the relay is
improved but still mixed: 8 of 11 lines pass decode, git37/git47 relay
their predecessor subjects' READY seconds verbatim (tier P), and git12
relays no second at all, so 3 of 11 lines admit no READY point.

## Evidence table — audited row t_261213054427fb6f98

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T05:44:27Z (row-id digits `261213054427`) | D | the row existed from that instant; the validity test every relayed second must pass | when git28 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone: board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); this brief relays no BURST-404 origin for git28 (it is a fill22c, not a fill7e, seat), and no branch ref for the row survives in this clone | NIC (+M code form) | the seat claimed it between filing and the first builder commit, by construction; a 404 shape, when it happens, is a board-side wait, never a seat fault | claim, BURST, mirror or pulse seconds; whether a 404 round happened at all |
| E3 | Builder commits | payload READY stanza at `studies/git28-wave263-landing-1212.md:334-341` (P) names branch `burst/t_261213054427fb6f98` and first-add sha `8e1065fc22b6c94eb2bf65154d9cc9be08c58034`, stating a second commit restates that sha; that object returns `fatal: git cat-file: could not get object info` (exit 128) in this clone this run | P (builder) + M (object absence) | the payload itself claims a first-add commit with that sha and a restating second commit, per Done-when 3 of its row — a quoted chain, not a measured one in this clone | builder commit seconds, builder span, or the exact sha text in the hub READY note |
| E4 | SEEN + READY at / sha | brief relays SEEN+READY at 2026-12-13T05:58:59Z (B), +872 s after E1 filing — the filing check passes, unlike wave263's -2531 s for this seat; machine-written in that order on green (`burst/supervisor.py:537-538`: SEEN pytest tail, then `READY <branch> <sha[:12]>`); the gate requires a SEEN before the newest READY and a sha prefix-match (`superleader/land_gate.py:110-159`). The brief relays no READY sha for git28; the P-tier candidate is E3's `8e1065fc...` | B + M (code form) + D (filing) + P (sha candidate) | a checked READY existed at that second, on this row's own clock — READY->LANDED below is a point, not the wave263 bracket | the SEEN pytest tail text; the exact sha text in the hub READY note (not in clone) |
| E5 | Landed squash | `5ed311c1ca90f068e2900276afb28cdb1a2b6b64`, parent `20ba0900d9e23ed053028ba7063801d9521ce1e3` (git24 wave263, 06:25:38Z), author == committer, both 2026-12-13T01:25:40-05:00 = 2026-12-13T06:25:40Z, 1 file +345 (`studies/git28-wave263-landing-1212.md`); subject labels the row `[fill22c]`, matching this brief's git28 label | M | the row's payload, identity and single file; exactly one landed squash names this row id in this clone | the builder branch head pre-squash (lander-rewritten; branch copies gone) |
| E6 | LANDED note / done_at | squash `5ed311c`, done 2026-12-13T06:28:43Z (B; brief quotes no LANDED-note sha on the git28 line — the only in-clone candidate carrying the file is `5ed311c`, E5) | B (+M for the squash) | the row left the seat at this instant; squash->done = 183 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `bf288a93b539eb70a9a79ceb1cb74eeeea626d78` at `5ed311c` == blob at HEAD for the payload file; ancestor exit 0 | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against the builder head's pre-squash bytes beyond the squash stat (E5) |
| E8 | First-try / FIX | 1 `--all --grep` hit for the row in this clone (the squash, E5); fleet-wide the same count is 1 for all 11 allocated rows (measured this run); the payload READY stanza (P, E3) frames its two builder commits as its own row's Done-when-3 restatement, not a hub FIX; this brief relays no FIX for git28; gate holds on FIX-after-READY (`superleader/land_gate.py:137` in `decide()`) | M + P + B | a bounded negative for a FIX round: none relayed, none in git objects reachable here; the payload's quoted chain is 2 builder commits by its own statement | a hub FIX note with no git trace; any pre-READY retry round (E2); the builder span (E3) |
| E9 | Chain latencies | filed->READY 872 s (32.8% of filed->done); READY->squash 1601 s (60.3%); squash->done 183 s (6.9%); filed->squash 2473 s (93.1%); READY->done 1784 s; filed->done 2656 s (44m16s) — all point values, because E4 passes decode (D+B+M) | D + B + M | every leg is a point; the split proves where the row's life went: 872 s claim+work, then a 1601 s lander queue (the fill22c cluster's squashes land inside 9 s, F2), then 183 s to the flip | the claim/work split inside filed->READY (NIC, E2) |
| E10 | Refill leg (this fill11b row) | done 06:28:43Z -> probe 2026-12-13T06:33:33Z (290 s, OPEN=0) -> probe 2026-12-13T06:36:02Z (439 s after done, 149 s after probe 1, OPEN=0) -> this row filed 2026-12-13T06:38:44Z (D, row-id digits `261213063844`) = 601 s after done, 162 s after probe 2 | B + D | the fill11b wave was filed 162 s after the second identical OPEN=0 probe; two identical probes gate the refill, per the brief | the trigger instant inside the probe->file interval |

## Wave position — wave267 allocated seats (11 seats, done order)

Tier B READY seconds and `done_at` from this brief's allocation lines;
tier M squash stamps and parent links read from this clone (commit
named in `git log --all --grep=<row>`, converted from `-05:00` to UTC);
tier D filings decoded this run; latencies are stdlib `datetime`
arithmetic recomputed this run, never inherited. † marks an allocation
whose brief READY second predates its own D-decoded filing (2 of 11;
its READY->squash and READY->done columns are then brief arithmetic on
an invalid clock, never an own-row latency). These 11 are the allocated
zeroed seats, not a claimed complete wave census.

| Pos (done order) | Seat | Filed (D) | READY (B) | Rdy-filed s | Squash (M) | done (B) | Rdy->squash s | Sq->done s | Rdy->done s |
|---|---|---|---|---:|---|---|---:|---:|---:|
| 1 | git26 | 05:44:24 | 05:58:32 | +848 | 06:25:33Z | 06:28:35 | 1621 | 182 | 1803 |
| 2 | git11 | 05:44:02 | 05:58:40 | +878 | 06:25:35Z | 06:28:38 | 1615 | 183 | 1798 |
| 3 | git24 | 05:44:21 | 05:58:41 | +860 | 06:25:38Z | 06:28:40 | 1617 | 182 | 1799 |
| 4 | **git28 (this seat)** | 05:44:27 | 05:58:59 | +872 | 06:25:40Z | 06:28:43 | 1601 | 183 | 1784 |
| 5 | git29 | 05:44:29 | 05:59:20 | +891 | 06:25:42Z | 06:28:45 | 1582 | 183 | 1765 |
| 6 | git12 | 06:16:33 | — (none relayed) | — | 06:25:44Z | 06:28:47 | bracket [0,551] | 183 | bracket [183,734] |
| 7 | git37 † | 06:14:12 | 05:16:43 | -3449 | 06:25:46Z | 06:28:50 | 4143 (invalid) | 184 | 4327 (invalid) |
| 8 | git44 | 06:14:21 | 06:24:19 | +598 | 06:25:56Z | 06:28:55 | 97 | 179 | 276 |
| 9 | git41 | 06:14:18 | 06:24:49 | +631 | 06:26:07Z | 06:28:58 | 78 | 171 | 249 |
| 10 | git47 † | 06:14:26 | 05:16:19 | -3487 | 06:26:16Z | 06:29:00 | 4197 (invalid) | 164 | 4361 (invalid) |
| 11 | git34 | 06:14:08 | 06:25:16 | +668 | 06:26:20Z | 06:29:03 | 64 | 163 | 227 |

Derived wave numbers (all stdlib, this run): squash span **47 s**
(06:25:33Z-06:26:20Z, all 11 measured), done span **28 s**
(06:28:35Z-06:29:03Z), span difference **-19 s**; squash order equals
done order at all 11 positions. Squash gaps in order: 2, 3, 2, 2, 2, 2,
10, 11, 9, 4 s. Parent chain in two segments — positions 1-7 (git26
parent `0a7a21ba`, a Feed commit 06:16:26Z outside the allocation,
then git26->git11->git24->git28->git29->git12->git37) and positions
8-11 (git44 parent `3fe9a720`, git3 SL-F row t_261213061626d40fae
06:25:48Z, then git44->git41->git47->git34) — the segment break is the
10 s gap before git44, and the intervening `3fe9a720` commit sits
between git37 (06:25:46Z) and git44 (06:25:56Z). git28's 183 s
squash->done lag sits at position 4 of 11 on both clocks. All 11
landed commits: author == committer, 1 file each, exactly one
`--all --grep` hit per allocated row.

### Wave267 relay census — all 11 allocation lines tested for a relayed second (B)

Each allocation line in this brief was checked for a relayed
SEEN+READY second (and sha) against its D-decoded filing: **11 of 11
lines relay a `done_at`; 10 relay a second; 8 of those 10 pass decode;
2 predate filing; 1 line (git12) relays no second.** The 2 failures are
traceable seat-keyed predecessor copies, at tier P: git37's relayed
05:16:43Z (and sha `2bdcc9adc5e1`) is verbatim the READY second/sha of
its wave266 subject t_261213045506e43f37 (`studies/git37-wave266-landing-1212.md:1`,
`:33`, `:117`), and git47's 05:16:19Z is verbatim its wave266 subject
t_261213044751b2887c's (`studies/git47-wave266-landing-1212.md:1`).
Against the neighbouring waves in this chain: wave263 relayed a second
on 22/22 lines but only 6/22 passed decode (16 pre-filed);
wave266 relayed 18/20 (`studies/git34-wave266-landing-1212.md:80`, via
`studies/git35-wave266b-landing-1212.md:192-193`); wave266b relayed
1/17 (the one relayed line passing); wave267 relays 10/11 with 8/11
passing. The 8 passing points are two populations that must not be
pooled: the five fill22c rows filed 05:44:02Z-05:44:29Z with
READY->squash 1582-1621 s (a 39 s spread), and three fill20c rows
(git34, git41, git44) filed 06:14:08Z-06:14:21Z with READY->squash
64-97 s. git12's bracket is [0, 551] s for READY->squash (filed->squash
551 s measured, E-analogue of wave266b git35). The relay fault's
third shape is therefore partial: presence mostly restored, decode
mostly passing, but the stale-copy failure survives on exactly the
fill20c sub-cohort (2 of its 5 lines), while the fill22c generator
line is clean 5/5.

## Findings

**F1 — This seat's READY clock is valid this wave: READY->LANDED is a point.**
Brief SEEN+READY 05:58:59Z minus D-decoded filing 05:44:27Z is
+872 s. The identical style of relay failed this seat in wave263
(04:12:50Z vs filed 04:55:01Z = -2531 s, `studies/git28-wave263-landing-1212.md`
E4/F1), so the wave267 audit names the contrast rather than assuming
it: git28's READY->squash 1601 s and READY->done 1784 s are point
values because the filing check passes, and any future audit quoting
them must re-run that check, not inherit it.

**F2 — The 1601 s READY->squash leg is a lander queue, not seat work.**
All five fill22c READY seconds cluster at 05:58:32Z-05:59:20Z (48 s
span) and their squashes at 06:25:33Z-06:25:42Z (9 s span); their
READY->squash legs run 1582-1621 s (39 s spread) for rows filed within
27 s of each other. A leg that tight across five independently-worked
rows is the sweep's clock: the seats were READY for ~1600 s while the
lander train arrived at 06:25:33Z. Ranking fill22c seats by
READY->squash would rank their position in a 9 s commit train.
Contrast the three passing fill20c rows, whose READY seconds
(06:24:19Z-06:25:16Z) land 64-97 s before their squashes — their work
finished into the train, not ahead of it.

**F3 — Span arithmetic again, now small: -19 s, perfect order, two segments.**
Squash seconds spread over 47 s collapse into a 28 s flip window
(span difference -19 s), squash order equals done order at 11/11, and
squash->done lags run 163-184 s in the tail (positions 8-11: 179, 171,
164, 163 s). The parent chain has two segments (7+4) broken by git3's
`3fe9a720` between positions 7 and 8, exactly where the squash gap
jumps to 10 s (the two largest gaps, 10 s and 11 s, bracket that
segment break). git28's 183 s at position 4 is therefore position
arithmetic on the commit clock, not seat speed — the same discipline
wave263 ranked first, now at -19 s scale rather than -208 s.

**F4 — The relay census is a mixture of three populations; pooling is invalid.**
Of the 11 lines: 8 admit READY points (but in two sub-populations,
READY->squash 1582-1621 s fill22c vs 64-97 s fill20c, F2); 2 admit only
the filed->squash bracket [0, 694] s / [0, 710] s because their relayed
seconds are predecessor copies (git37 -3449 s, git47 -3487 s, tier P
traced above); 1 admits [0, 551] s because no second was relayed
(git12). A single fleet "READY->LANDED" statistic over these 11 would
mix points, brackets and invalid arithmetic — the wave266b audit's
F4, now with the invalid-clock population back at 2/11 after wave266b
had pushed it to omission-only. The generator gate wave263 and
wave266b ranked first (presence + row-id keying + decode) would catch
all three shapes; it is still absent from this clone (`tools/` holds
only `study_freshness_check.py`, measured this run).

**F5 — First-try in the bounded form, fleet-wide; builder shas are not landed shas.**
Exactly one landed squash names each of the 11 rows (E8), and this
brief relays no FIX for any of them; the gate's FIX-after-READY hold
(`superleader/land_gate.py:137`) has nothing to act on in evidence.
This seat's payload READY stanza (P) names builder first-add
`8e1065fc...` (object absent here, exit 128) — a builder tip
superseded by landing, never the landed squash `5ed311c`. The same
tier split applies fleet-wide: git37's relayed `2bdcc9adc5e1` resolves
to no object in this clone (exit 128) and is in any case its
predecessor subject's sha (P), not its landed squash `f98937d`.
Honest form: "11 landed squashes, 1 per row, builder chains P-quoted,
FIX rounds: none in evidence."

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal
(passing/gain, C6/C14), not more evidence; **M** = measurable next wave;
**D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Lock presence + row-id keying + decode into the brief generator as one gate: every allocation line relays its SEEN+READY second keyed by exact row id (never by seat), validated >= the row's decoded filing, else the line relays `n/p` and the leg is reported as the bracket [0, filed->squash].** Wave267 is the gate's third refutation in three shapes: wave263 stale (16/22 pre-filed), wave266b omitted (1/17 present), wave267 mixed (8 pass, 2 predecessor copies git37/git47, 1 omitted git12) — a habit that varies by sub-cohort (fill22c clean 5/5, fill20c 3/5) is not a property of the generator. One presence check + one decode compare per line (`tests/test_fill23_claim_to_land_1210.py` definitions); red on wave267's git37 (-3449 s), git47 (-3487 s) and git12 (absent) lines, green on git28's +872 s line. The presence+decode gate wave266b ranked first, still absent, now with a third failure shape to catch. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Quote span difference and parent segments before any cohort latency comparison, and split READY->squash by filing sub-cohort: wave267 squash span 47 s, done span 28 s, difference -19 s, order 11/11, segments 7+4 broken by git3's `3fe9a720`; the five fill22c legs (1582-1621 s) are a lander queue into a 9 s squash train, the three passing fill20c legs (64-97 s) are work finishing into the train — never pool them into one READY->LANDED statistic.** | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Report READY->LANDED as a bracket whenever the relayed second fails decode or is absent: git37 [0, 694] s, git47 [0, 710] s, git12 [0, 551] s (filed->squash legs), never the brief-arithmetic 4143 s / 4197 s points on predecessor clocks.** Validated rows keep points (git28 1601 s to squash); invalid rows keep brackets; the two populations are never pooled. | 5 | 5 | 5 | 5 | 4 | **24** |
| 4 | **Trace a pre-filed READY second to its source before naming its cause: git37's 05:16:43Z + sha `2bdcc9adc5e1` and git47's 05:16:19Z are verbatim their wave266 subjects' READY relays (tier P, `studies/git37-wave266-landing-1212.md:1,33`, `studies/git47-wave266-landing-1212.md:1`) — a seat-keyed carry, measurable; a carried clock with no trace stays NIC, never filled.** | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Grade landing rows in the bounded form — landed squashes naming the row (1 each, 11/11 here) + "FIX rounds: none in evidence" — never bare "first-try"; keep relayed builder READY shas (`8e1065fc...` here, `2bdcc9adc5e1` for git37) distinct from landed squash shas (`5ed311c`, `f98937d`), both absent-object builder tips at exit 128.** | 4 | 4 | 5 | 4 | 4 | **21** |

**Winner: rule 1 (24/25, tied with rules 2-3 on points, ahead because
rule 1 is the check that makes every other leg in every future wave
trustworthy) — DO THIS FIRST: gate presence, row-id keying and decode
of every relayed READY second in the generator.** Wave267 is the third
shape of the same un-gated fault: the relay improved to 8/11 passing
with no code change anyone can point to in this clone, while the
fill20c sub-cohort kept the stale-copy failure wave263 measured and
git12 dropped its second entirely. Rules 2-3 keep the
span/segment arithmetic and the bracket discipline visible until the
gate lands. Rules 4-5 keep carried-clock tracing and the bounded
FIX verdict honest.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill11b brief (row t_261213063844fd9060, cycle267): 11 allocations with done seconds (git28 done 2026-12-13T06:28:43Z, SEEN+READY 05:58:59Z; git37 SEEN+READY 05:16:43Z sha `2bdcc9adc5e1`; git12 no second relayed), sweep window 06:28:35Z-06:29:03Z, probes 06:33:33Z/06:36:02Z OPEN=0, scoped landed >=1318 (cycle267) | 2026-12-13 | tool (60d) | E2/E4/E6/E8/E10; cohort table; census; F1, F4, F5 |
| S2 | git replay this session at HEAD `9a5f6427` (2026-12-13): git28 squash `5ed311c1` (parent `20ba0900d9e2`, author == committer 2026-12-13T01:25:40-05:00, 1 file +345), blob `bf288a93b539` == HEAD blob, ancestor exit 0, 11 allocated squashes 06:25:33Z-06:26:20Z in two parent segments 7+4, one `--all --grep` hit per row, payload builder sha `8e1065fc...` and git37 relayed sha `2bdcc9adc5e1` both absent as objects (exit 128) | 2026-12-13 | tool (60d) | E3/E5/E7/E8; cohort commits; F2, F3, F5 |
| S3 | the audited row's own landed payload — `studies/git28-wave263-landing-1212.md` (landed squash `5ed311c1`, 2026-12-13T06:25:40Z; Study date 2026-12-13): READY stanza lines 334-341 naming builder first-add `8e1065fc...` and the restating second commit, its own pre-filed-clock audit E4/F1 (04:12:50Z vs filed 04:55:01Z = -2531 s) | 2026-12-13 | method (2y) | E3/E8; F1, F5 |
| S4 | predecessor-copy trace (tier P) — `studies/git37-wave266-landing-1212.md` (2026-12-13, landed commit `2d3061b`): its subject's SEEN+READY 05:16:43Z at lines 1, 33 and sha `2bdcc9adc5e1` at line 117 — verbatim git37's wave267 relay; and `studies/git47-wave266-landing-1212.md` (2026-12-13, landed commit `f2b0732`): its subject's SEEN+READY 05:16:19Z at line 1 — verbatim git47's wave267 relay | 2026-12-13 | method (2y) | census; F4 |
| S5 | nearest-wave control — `studies/git35-wave266b-landing-1212.md` (landed commit `4b95a73`, 2026-12-13T06:11:29Z; Study date 2026-12-13): wave266b relay census 1/17 present, wave266 control 18/20 relayed (line 193, via `studies/git34-wave266-landing-1212.md:80`), scoped landed >=1306 (cycle266b) — the omission shape wave267 partially reverses | 2026-12-13 | method (2y) | census contrast; F4; ranking rule 1 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `STALL_S = 7*60` `:36`, `notes_of` drops `at` `:102-106`, SEEN/READY `hub.note` pair `:537-538`, BURST-404 note form `:474` | 2026-12-12 | tool (60d) | E2/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds (`:137`), READY sha prefix-match | 2026-12-09 | tool (60d) | E4/E8; F5 |
| S8 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:147` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1/E4/E9/E10; census; F1, F4 |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds, `Study date:` reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-10 | tool (60d) | source classing; CHECK |

Dated tally: S1-S9 = 9 dated sources (proven math not counted toward
the 5), every tool source inside the 60-day threshold at the
2026-12-13 reference date; no number above rests on an invented
timestamp. Proven math (any age, not counted): stdlib `datetime`
arithmetic for every delta, span, share and bracket above.

Note on S1's scoped count: cycle266b froze at >=1306 (S5); the 11
allocated wave267 rows alone give >=1317 by that arithmetic, inside
S1's >=1318 (B) — the brief's figure implies at least one further
scoped land since the cycle266 freeze (or an earlier undercount),
which this clone cannot distinguish (NIC); no conclusion above rests
on it.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave267-landing-1212.md`
  -> measured below on the committed file (see CHECK output).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave267-landing-1212.md`
  -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds
  one markdown file and changes no code, no test and no module).
- Replay proofs: `git log --all --grep=t_261213054427fb6f98 --oneline`
  (1 line, `5ed311c`); `git rev-parse 5ed311c:studies/git28-wave263-landing-1212.md`
  == `git rev-parse HEAD:studies/git28-wave263-landing-1212.md`
  (`bf288a93b539...`).

## CHECK output (measured this run by the checker sub-agent on the
## first committed file `73f250a2bbf911e1b6bbeba7ad790f14845bffdf`, exit 0 each)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave267-landing-1212.md
27
# >=5 required (Done-when 1); 9 dated sources S1-S9 above
$ python3 tools/study_freshness_check.py studies/git28-wave267-landing-1212.md
studies/git28-wave267-landing-1212.md: dated=23 oldest=2026-12-09 reference=2026-12-13
# exit 0, no STALE line
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed, 5 warnings in 93.23s (0:01:33)
# exit 0; this study adds one markdown file and changes no code
$ git log --all --grep=t_261213054427fb6f98 --oneline
5ed311c SL-GOAL study git28-wave263-landing-1212 [fill22c] (burst agent git28, row t_261213054427fb6f98)
# exactly one commit names the subject row -> bounded first-try (E8, F5)
$ git rev-parse 5ed311c:studies/git28-wave263-landing-1212.md ; git rev-parse HEAD:studies/git28-wave263-landing-1212.md
bf288a93b539eb70a9a79ceb1cb74eeeea626d78
bf288a93b539eb70a9a79ceb1cb74eeeea626d78
# PASS-EQUIV: landed blob == HEAD blob (E7)
```

## READY

READY: branch `burst/t_261213063844fd9060`; sha
`73f250a2bbf911e1b6bbeba7ad790f14845bffdf` — the commit that first
added this file alone (one file +377 lines). CHECK output: brief
CHECK **28** >= 5 required on this final file (27 on the first
committed file, measured by the checker sub-agent; this restating
commit adds only the CHECK-output block and this stanza);
freshness exit 0 `dated=25` no STALE on this final file (23 on the
first committed file); full suite **5093 passed,
4 skipped, 312 xfailed** (exit 0). This second commit restates that
sha with these measured outputs, per Done-when 3. The pre-existing
`opencode.json` harness edit present before this row's first edit is
left uncommitted and unstaged. Subject landed squash
`5ed311c1ca90f068e2900276afb28cdb1a2b6b64` (git-measured, blob-equal
`bf288a93b539`).

## FILES

- studies/git28-wave267-landing-1212.md (new; the only file this row adds).
