# git23 wave241 landing 1212: auditing my own SL-F row t_26121222460092533a — RED-push 22:56:15Z, pulse flip todo 00:02:36Z, SEEN+READY 00:04:06Z, FIX round-1 00:11:28Z (opencode.json outside FILES), re-READY 00:16:36Z sha `11d5ce2b7de5`, LANDED squash `a7946bcb412f` 00:27:42Z, done 00:31:36Z — the only FIX-round row in the 20-seat allocation, FIX legs 750 s, re-READY->done 900 s (2nd-shortest of 20), RED->pulse 3981 s = 62.8% of filing->done 6336 s

Study date: 2026-12-12
Seat: git23 · Audited row: t_26121222460092533a (SL-F C13 row: reword the one-source rule into one
command; its landed payload is `skills/superleader/references/memory-playbook.md`, 1 file) ·
This (fill20) row: t_2612130039351fe81a
Slug: `git23-wave241-landing-1212.md` · File: `studies/git23-wave241-landing-1212.md`

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git23-wave241-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git23-wave241-landing-1212.md` -> 0 lines. No other row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20 brief (cycle241 replacements); the burst_lander
  sweep READY19 + git41 done 00:29:57Z-00:31:39Z zeroed the twenty allocated seats, leader
  probes 00:33:53Z and 00:36:34Z each OPEN=0, scoped landed >=1046 (cycle241). This worktree
  branch is `burst/t_2612130039351fe81a` at HEAD `515968e353b54325358e1757e39c21c7df61283f`
  (tier M).
- Repo freeze (tier M): HEAD `515968e` (above); the audited squash `a7946bcb412f` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:19:22Z (`date -u`, read this session before the
  first edit to this file; the fleet study date stays 2026-12-12 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC).
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (`tools/` holds
`study_freshness_check.py` only, measured this run), so this 5-part note ships inside the
row's only file, as in `studies/git38-wave238-landing-1212.md:39-70`.

- ASKS: audit my own just-landed row t_26121222460092533a (brief chain: RED-push 22:56:15Z ->
  pulse flip todo 00:02:36Z -> SEEN+READY 00:04:06Z -> FIX round-1 00:11:28Z opencode.json
  outside FILES -> re-READY 00:16:36Z sha `11d5ce2b7de5` -> LANDED `a7946bcb412f`, done
  00:31:36Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, then
  >=5 dated sources + ranked fleet lesson (first = do first). Cite row ids + timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (git23 wave222 and earlier, same tiered-table form)
  instead of rebuilding the method. What is new here: this is the only allocated wave241 row
  whose brief relays a FIX round, so the audit must grade both READY legs (first READY->done
  1650 s containing the FIX, re-READY->done 900 s point) and prove the landed payload is
  FILES-clean in git (M), not on the brief's word.
- DATA: (a) brief clocks (B): the six instants above plus done 00:31:36Z, probes
  00:33:53Z/00:36:34Z OPEN=0, scoped landed >=1046 cycle241; (b) measured in this clone (M):
  squash `a7946bcb412f` (parent `49e1b2f2ea37`, author == committer, both
  2026-12-12T19:27:42-05:00 = 2026-12-13T00:27:42Z, 1 file +2 -2), blob at the squash ==
  blob at HEAD (`820b007092da`) for the payload, ancestor exit 0, re-READY sha `11d5ce2b7de5`
  absent (`git cat-file` fatal), subject branch absent local and remote; (c) the 19 sibling
  allocations' SEEN+READY/done seconds from the same brief for the wave band.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) leg decomposition (filed / RED / pulse / READY / FIX / re-READY / squash / done);
  (4) wave241 position of the 20 allocated seats by done_at and READY->done;
  (5) first-try graded as the FIX-round count it actually is; (6) sources;
  (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, every leg
  point-valued from relayed or measured clocks, FIX round graded with its two legs,
  9 counted dated sources, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My SL-F row t_26121222460092533a went RED-push -> pulse flip -> SEEN+READY -> FIX (opencode.json
outside FILES) -> re-READY -> LANDED in the wave241 sweep. What does its note chain prove,
where did its 6336 s of life actually go, was it first-try, and what should the fleet do first?

Answer in its own terms: it was not first-try — exactly one FIX round sits between the two
READYs (READY->FIX 442 s, FIX->re-READY 308 s, 750 s of the 1650 s first-READY->done leg);
the landed payload is nevertheless FILES-clean in git (1 file, opencode.json absent from the
squash diff, tier M); the longest leg of the row's life is neither work nor FIX but the
3981 s RED-push -> pulse-flip wait (62.8% of filing->done); and after re-READY the row moved
READY->done in 900 s, the 2nd-shortest of the 20 allocated seats.

## Evidence table — audited row t_26121222460092533a

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:46:00Z (row-id digits `261212224600`) | D | the row existed from that instant | when git23 claimed it |
| E2 | RED-push | 2026-12-12T22:56:15Z, 615 s after filing | B | a push at a named second, 10m15s into the row's life, before any pulse flip | the pushed bytes (builder branch absent here) or the RED test state |
| E3 | Pulse flip todo | 2026-12-13T00:02:36Z, 3981 s after RED-push | B | the row became pulse-visible as todo at this named second | why 66m21s elapsed (board/cycle timing has no carrier in this clone) |
| E4 | SEEN + READY at | 2026-12-13T00:04:06Z, 90 s after the flip; first READY sha not relayed | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, READY sha = branch head at `:538`); same-second posting is the code's normal shape | the first READY's sha (NIC: brief relays none, no ref in clone) |
| E5 | FIX round-1 | 2026-12-13T00:11:28Z, 442 s after SEEN+READY; wording relayed: opencode.json outside FILES | B (instant/wording) + M (mechanism) | a FILES-scope send-back, the known harness-file trap (`studies/files-section-acceptance-1210.md` A3/A4: same opencode.json wording on earlier rows); a FIX after READY holds the row until a new READY answers it (`superleader/land_gate.py:110-115`, `:131-137`) | the FIX note's exact text or author (hub notes are not in this clone) |
| E6 | Re-READY at / sha | 2026-12-13T00:16:36Z, sha `11d5ce2b7de5`, 308 s after the FIX | B (at/sha) + M-negative | the newest READY after the FIX is the landable one (`superleader/land_gate.py:110-115`); `git cat-file 11d5ce2b7de5` is fatal in this clone and no ref names this row, so the builder tip's bytes are NIC | equality of the builder tip against the landed squash |
| E7 | Landed squash | `a7946bcb412fdf812a85d3a540d3573c066ad914`, parent `49e1b2f2ea373f9aa4dd8e1bdcf9ea72d2566a91`, author == committer, both 2026-12-12T19:27:42-05:00 = 2026-12-13T00:27:42Z, 1 file +2 -2 (`skills/superleader/references/memory-playbook.md`) | M | the payload, its single file and its landing instant; exactly one commit in `--all` names this row id | the pre-squash builder bytes (E6, NIC) |
| E8 | Squash equivalence | blob `820b007092da` at `a7946bcb412f` == blob at HEAD for the payload; ancestor exit 0 | M | the lander squashed exactly one FILES path and nothing after it changed the payload | equality against the builder's pre-squash bytes (NIC) |
| E9 | LANDED note / done_at | sha `a7946bcb412f`, done 2026-12-13T00:31:36Z, 234 s after the squash commit | B (+M for sha) | the row left the seat at this instant; squash->done = 234 s | any hub note second beyond the relayed `done_at` |
| E10 | Payload content | rule 14 reworded to end "never carry a copy in the displaying tool's own code" + the one matching checklist line mirrored; opencode.json absent from the diff | M | the FIX's scope verdict is visible in git: the landed diff is the one payload file only; the pin test's fragments survive (`tests/audit/test_memory_playbook_c13.py:95`), action still opens with "read " | that the builder branch ever contained opencode.json (E6, NIC) — only that the landed state excludes it |
| E11 | Leg latencies | filing->RED 615 s; RED->pulse 3981 s; pulse->READY 90 s; READY->FIX 442 s; FIX->re-READY 308 s; re-READY->squash 666 s; squash->done 234 s; first-READY->done 1650 s; re-READY->done 900 s; filing->done 6336 s (1h45m36s) | B + D + M | every leg a point value; FIX legs 750 s = 45.5% of first-READY->done and 11.8% of the row's life; RED->pulse = 62.8% of the life | the split of RED->pulse or of READY->FIX into wait vs work (NIC) |
| E12 | Refill leg (this fill20 row) | done 00:31:36Z -> probe 00:33:53Z (137 s, OPEN=0) -> probe 00:36:34Z (298 s, OPEN=0) -> this row filed 2026-12-13T00:39:35Z (D) = 479 s after done, 181 s after probe 2 | B + D | the fill20 wave was filed 181 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave241 allocated seats (20, by done_at)

Tier B SEEN+READY/done seconds from this brief, tier M squash stamp for git23 only, tier D
filing. READY->done recomputed this run (stdlib `datetime`); git23's row uses its re-READY
second (00:16:36Z), its first READY (00:04:06Z) shown separately in E11. These twenty are the
allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | SEEN+READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git49 | 00:10:04Z | 00:29:57Z | 1193 |
| 2 | git17 | 00:11:35Z | 00:30:01Z | 1106 |
| 3 | git33 | 00:11:51Z | 00:30:06Z | 1095 |
| 4 | git9 | 00:12:09Z | 00:30:11Z | 1082 |
| 5 | git10 | 00:12:16Z | 00:30:19Z | 1083 |
| 6 | git39 | 00:12:39Z | 00:30:23Z | 1064 |
| 7 | git36 | 00:12:54Z | 00:30:28Z | 1054 |
| 8 | git8 | 00:12:59Z | 00:30:35Z | 1056 |
| 9 | git40 | 00:13:03Z | 00:30:41Z | 1058 |
| 10 | git5 | 00:13:14Z | 00:30:47Z | 1053 |
| 11 | git35 | 00:13:16Z | 00:30:49Z | 1053 |
| 12 | git7 | 00:13:21Z | 00:30:54Z | 1053 |
| 13 | git32 | 00:13:41Z | 00:31:05Z | 1044 |
| 14 | git6 | 00:14:14Z | 00:31:10Z | 1016 |
| 15 | git34 | 00:14:46Z | 00:31:16Z | 990 |
| 16 | git31 | 00:15:07Z | 00:31:23Z | 976 |
| 17 | git38 | 00:15:31Z | 00:31:28Z | 957 |
| 18 | git37 | 00:16:29Z | 00:31:34Z | 905 |
| 19 | git23 | 00:16:36Z (re-READY) | 00:31:36Z | 900 |
| 20 | git41 | 00:24:34Z | 00:31:39Z | 425 |

Derived wave numbers (all recomputed this run): done span **102 s** (00:29:57Z-00:31:39Z);
the 19 first-try siblings' READY->done range **425-1193 s**, git23's re-READY->done 900 s is
the 2nd-shortest of the 20 (only git41's 425 s is shorter) and its done_at is 19th of 20.
Git23's squash sits in a lander chain 5 s behind git37's (`49e1b2f2ea37`, 2026-12-13T00:27:37Z,
tier M): squashes were committed in rapid sequence at 00:27Z, then done flips posted in the
102 s window above, which is why every seat's READY->done lands in one band regardless of
when its READY posted. No other allocated brief line relays a FIX; git23 is the only
FIX-round row in this allocation as relayed (tier B bounded negative: a sibling FIX with no
brief trace would not show).

## Findings

**F1 — Not first-try: one FIX round, and the landed payload proves it was answered.** The
chain READY 00:04:06Z -> FIX 00:11:28Z -> re-READY 00:16:36Z is exactly the shape the gate
requires (`superleader/land_gate.py:131-137`: a FIX after READY holds the row; the newest
READY decides): the seat did not land on the invalidated first READY. In git the answer is
visible at the payload level — the squash diff is the single payload file with opencode.json
absent (E7/E10). What git cannot prove is the builder tip (E6: sha `11d5ce2b7de5` absent
here), so "FIX answered" is tier M for the landed state and tier B for the branch that
carried it. Grading this row "first-try" would erase the only FIX round in the allocation.

**F2 — The FIX cost 750 s; the pulse wait cost 3981 s. The headline leg is not the work leg.**
READY->FIX (442 s) + FIX->re-READY (308 s) = 750 s, 45.5% of first-READY->done. But the
row's longest leg by far is RED-push -> pulse flip, 3981 s = 62.8% of its 6336 s life (E11):
ten minutes' work to the push, ninety seconds from visibility to READY, then two-thirds of
the life waiting for the pulse to flip the row to todo. Neither leg's internal wait/work
split is in this clone (NIC), which is precisely why both legs need their own stamp in
every brief: a report quoting only filing->done (6336 s) or only READY->done (900 s)
misattributes the row three different ways.

**F3 — After re-READY, git23 was the wave's second-fastest closer.** re-READY->done 900 s
puts it behind only git41 (425 s, READY posted 00:24:34Z, five minutes before its flip) and
ahead of every first-try sibling (905-1193 s). Its done_at is nevertheless 19th of 20,
because done flips compress into a 102 s sweep window while READY seconds spread over
1190 s: position in `done_at` order measures the flip posting, not the seat. The FIX round
cost git23 its place in the READY order, not its landing speed (F1) — quoting done_at rank
alone would read this row as slow when its post-FIX leg was the wave's second-quietest.

**F4 — The opencode.json trap is structural, not a seat slip.** The FIX wording ("opencode.json
outside FILES") is the same class recorded for git24/git36 in
`studies/files-section-acceptance-1210.md` (2026-12-10): a harness-owned config file sits
dirty in every seat's worktree (measured this run: this worktree's `opencode.json` is
modified before my first edit, 1 line, left uncommitted below). A builder who stages the
whole tree (`git add -A`) ships the harness file; a builder who stages only the FILES paths
cannot. The previous git23 audit already carried the hygiene rule ("the pre-existing harness
opencode.json edit ... is left unstaged", `studies/git23-wave222-landing-1212.md`); the FIX
here shows the rule failing once at the builder branch despite being known at the seat —
knowledge in a playbook line is not the pathspec habit.

**F5 — The payload edit itself is a model of the FILES delta.** One file, two lines changed
(rule 14 plus its one checklist mirror), every pin-test fragment preserved
(`tests/audit/test_memory_playbook_c13.py:95`), rules 1-14 unrenumbered (current file lines
47-51 read in order). The landed diff (E10) is the smallest change that carries the C13
reword, and it is exactly the file the brief's FILES scope names. The row's only scope
failure was the harness file beside the payload, never the payload.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth (does the
rule remove a measured leg or a measured FIX), **C2** replayability (a second reader derives
the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already has),
**C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Stage only the FILES paths by explicit pathspec, then read `git status` once before READY and confirm only those paths are staged: the harness `opencode.json` edit is dirty in every seat (measured here too), and it is the sole reason this row needed a FIX round (750 s of its 1650 s first-READY->done).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay all six clocks on every allocation line — RED-push, pulse flip, SEEN+READY, FIX if any, re-READY, done (as this brief does for git23) — because they turn every leg into a point value and expose the longest leg (here RED->pulse 3981 s, 62.8% of the life) instead of burying it in filing->done.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Grade any row with a FIX between READYs in bounded form — READY->FIX leg + FIX->re-READY leg + "landed payload FILES-clean (M) / builder tip NIC" — never bare "first-try", and never read its done_at rank as seat speed (git23: 19th of 20 by done_at, 2nd by re-READY->done).** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Quote the longest-leg share beside every row latency (RED->pulse 62.8% here): it is the only leg a READY->done headline hides, and it separates pulse/cycle wait from seat work before anyone is blamed for either.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **State builder-sha resolvability in the audit (resolves here / absent here) as its own tier cell: `11d5ce2b7de5` is fatal in this clone, so branch-byte claims stay NIC instead of hardening into fact in the next study that cites this one.** | 3 | 5 | 4 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: stage by FILES pathspec and read `git status`
before READY, because it removes the only FIX round in the wave241 allocation (750 s) at
the cost of a habit two prior studies already record.** Rule 2 lands next: the six relayed
clocks are what make this file's F2/F3 point values possible at all. Rule 3 keeps the next
FIX row honest in both directions — its legs named, its post-FIX speed not misread from
done_at order. Rule 4 keeps the 62.8% pulse wait visible next to every latency headline.
Rule 5 stops an absent builder sha from becoming a cited fact downstream.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20 brief (row t_2612130039351fe81a): git23 allocation line (RED-push 22:56:15Z, pulse flip 00:02:36Z, SEEN+READY 00:04:06Z, FIX 00:11:28Z opencode.json outside FILES, re-READY 00:16:36Z sha `11d5ce2b7de5`, LANDED `a7946bcb412f`), 19 sibling allocations with READY/done seconds, probes 00:33:53Z/00:36:34Z OPEN=0, scoped landed >=1046 (cycle241) | 2026-12-13 | tool (60d) | E2-E6, E9, E11, E12; wave table; F1-F3 |
| S2 | git replay this session at HEAD `515968e`: squash `a7946bcb412fdf812a85d3a540d3573c066ad914` (parent `49e1b2f2ea37`, author == committer 2026-12-12T19:27:42-05:00, 1 file +2 -2), blob `820b007092da` == HEAD blob, ancestor exit 0, builder sha `11d5ce2b7de5` fatal, subject branch absent local/remote | 2026-12-13 | tool (60d) | E6-E10; F1, F3, F5 |
| S3 | tool: landed payload — `skills/superleader/references/memory-playbook.md` rule 14 + checklist mirror at squash `a7946bcb412f` and at HEAD (lines 47-51, 99), pin fragments intact | 2026-12-13 | tool (60d) | E10; F5 |
| S4 | tool: pin test — `tests/audit/test_memory_playbook_c13.py` (last touch `c90df4f`, 2026-12-11): fragment list at `:95`, verb-led "read " action, exactly one checklist mirror | 2026-12-11 | tool (60d) | E10; F5 |
| S5 | tool: lander gate — `superleader/land_gate.py` `decide()` at `:110-115`, newest READY decides, FIX-after-READY hold at `:131-137` (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E5, E6; F1 |
| S6 | tool: burst supervisor note writers — `burst/supervisor.py:537-538` SEEN then READY-with-sha (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E4; F1 |
| S7 | method: FILES-acceptance census — `studies/files-section-acceptance-1210.md` (2026-12-10): A3/A4 opencode.json outside-FILES FIXes on git24/git36, dirty-tree cause named | 2026-12-10 | method (2y) | E5; F4 |
| S8 | method: seat precedent — `studies/git23-wave222-landing-1212.md` (2026-12-12): opencode.json left unstaged as standing seat hygiene; tiered evidence form reused here | 2026-12-12 | method (2y) | F4; form |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share and rank above | 2026-12-13 | proven math | E11, E12; wave table |

Dated tally: S1-S9 = 9 dated sources (S10 proven math not counted toward the 5), every tool
source inside the 60-day threshold at the 2026-12-12 reference date; no number above rests
on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave241-landing-1212.md` -> **29** (>= 5, Done-when 1; measured this session on the committed file, re-measured by the checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave241-landing-1212.md` -> exit 0, `dated=18 oldest=2026-12-09 reference=2026-12-12`, no STALE line (measured this session and by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, ran by the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612130039351fe81a`; sha `b2a2a53a81874ee390532a478ad92953e2fbea68` — the commit that first added this file alone (one file +243 lines). The brief CHECK, freshness tool and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **29** >= 5 required; freshness exit 0 `dated=18` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git23-wave241-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
