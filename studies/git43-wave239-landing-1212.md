# git43 wave239 landing 1212: row t_261212225031b7424f — READY second not relayed for this seat (band (179 s, 3468 s]) -> landed squash cab6886 2026-12-12T23:57:01Z -> LANDED note 2026-12-13T00:00:00Z: flip point 179 s, first-try in the FIX sense, and the wave239 batch (5 squashes in 133 s, 5 LANDED notes in 26 s) makes a pooled flip a queue-position artifact

Study date: 2026-12-13
Slug: `git43-wave239-landing-1212` · Seat: git43 · This (fill5e) row: t_261213001119361d65
Audited row: t_261212225031b7424f (SL-GOAL fill1h, cycle233/239 lineage — the row id decodes to its 2026-12-12T22:50:31Z filing and the same id carried the wave233 study before this cut)
Vehicle landed by the audited row: `studies/git43-wave233-landing-1212.md` (commit
`cab68867e45353a8d0350b647a635ca5c3a4fecb`, 1 file +354 -0, lander-rewritten)

FILES: `studies/git43-wave239-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured this run)

`test -e studies/git43-wave239-landing-1212.md` -> absent; `ls studies/ | grep -c wave239`
-> 0; `git log --all --oneline -- studies/git43-wave239-landing-1212.md | wc -l` -> 0. No
row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill5e brief t_261213001119361d65 — its leader probes
  are 2026-12-13T00:06:24Z and 2026-12-13T00:08:38Z with OPEN=0 for this seat, identical;
  its allocation is the audited row done at 2026-12-13T00:00:00Z [fill1h]; the same
  allocation list relays SEEN+READY in todo for the sibling seats git16 (2026-12-12T23:48:19Z,
  sha 6f1bdcf7034d) and git19 (2026-12-12T23:48:21Z, sha 46aa7004d889) but no READY second
  or sha for git43; its other-open-row list is quoted at that instant.
- Repo freeze (tier M): this worktree HEAD is `515968e353b54325358e1757e39c21c7df61283f`
  (`git rev-parse HEAD`, the branch base = origin/main at pickup); the audited squash
  `cab6886` is an ancestor of HEAD (`git merge-base --is-ancestor cab6886 HEAD`, exit 0).
- Wall-clock freezes (tier M, `date -u`): the absence measurements were read at
  2026-12-13T01:18:55Z; the retention bounds below are stated against that named instant,
  never smoothed.
- Wave239 clocks: filing 2026-12-12T22:50:31Z (tier D, row-id decode `261212225031`);
  pickup 2026-12-12T23:02:12Z (tier P, quoted by the landed predecessor payload's reflog
  note); landed squash 2026-12-12T23:57:01Z (tier M, committer
  `2026-12-12T18:57:01-05:00` converted); LANDED note 2026-12-13T00:00:00Z (tier B);
  probes 2026-12-13T00:06:24Z + 00:08:38Z (tier B); this row filed 2026-12-13T00:11:19Z
  (tier D, row-id decode `261213001119`) and picked up 2026-12-13T01:17:00Z (tier R, this
  worktree's reflog entry, unix 1797124620).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`for-each-ref`/`cat-file`/
`fsck`/`merge-base`/`date -u`). **R** = reflog-measured (a local worktree reflog entry;
folded under M, named where it is the only source of an instant — this row's pickup).
**B** = brief-relayed hub clock (no live board read is claimed this run; the board is
gitignored, so every hub instant below is B or NIC). **D** = row-id decode (first 12 digits
as YYMMDDHHMMSS UTC; method validated 2026-12-10, `tests/test_fill7_cohort_completion_1210.py`
method note). **P** = quoted by a landed payload in this clone. **NIC** = not in clone,
named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit this seat's just-landed row t_261212225031b7424f (brief: done_at
  2026-12-13T00:00:00Z, [fill1h]): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency,
  first-try or FIX rounds, then >= 5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The audited
  row's payload is `studies/git43-wave233-landing-1212.md` (2026-12-12), which fixed the
  point-vs-band READY form, the tier key, the decode, the payload-self-contained lesson
  (its own audited wave222 payload had an empty CHECK section and no restating commit) and
  the seat's chain form; the sibling fill audits in the same wave239 allocation list
  (git16/git19, SEEN+READY relayed at 23:48:19Z/23:48:21Z) fix the relay form this cut
  lacks for git43. This file adds only what is new: (a) the fill5e allocation relays no
  READY second or sha for git43, so READY->LANDED stays an open BAND (179 s, 3468 s] with
  the flip leg a separable point (179 s); (b) the audited payload's CHECK output IS filled
  at the landed blob — the wave233 lesson applied — while its pushed-tip sha is still NIC
  and its object destroyed; (c) the wave239 group is re-measured as a batch (5 squashes in
  133 s, 5 LANDED notes in 26 s, flips descending 249/244/204/179/142 s); (d) the retention
  window is re-bounded for this branch at the 01:18:55Z freeze.
- DATA: (a) brief clocks (B): audited row done 2026-12-13T00:00:00Z; the five seats zeroed
  by done_at 23:59:41Z-00:00:07Z (git12 23:59:54Z [fill13], git14 00:00:07Z [fill11],
  git16 23:59:41Z SEEN+READY todo 23:48:19Z sha 6f1bdcf7034d [fill13], git19 23:59:48Z
  SEEN+READY todo 23:48:21Z sha 46aa7004d889 [fill11], git43 00:00:00Z [fill1h]); probes
  00:06:24Z + 00:08:38Z OPEN=0 identical; scoped landed >= 1019 (cycle239); "restores open
  >= 50 and every-seat >= 1"; each study sized 15-60 min; READY pending lander: git50/git46
  claimed + git23/git45/git48 todo (git23 recovered RED->READY 00:04:06Z); BURST rows
  claimed/todo on 404-mirror (fill10/13/11/5d/2d/1i/1j/4d briefs); (b) measured in this clone
  2026-12-13 (M/R): squash `cab6886` (single parent `2dd8983`, child `ba8c4b8`, author ==
  committer = the landing bot, committer 2026-12-12T18:57:01-05:00 = 23:57:01Z, 1 file
  +354 -0, blob `566b94a2` == blob at HEAD, ancestor exit 0); exactly 1 squash in `--all`
  names the row; 0 refs match `burst/t_261212225031b7424f`; `git cat-file -t 79766c6bc3f4`
  (the payload's first-added sha) -> `fatal: Not a valid object name`;
  `git fsck --unreachable --no-reflogs` -> 0 lines; the row's worktree absent from the 9
  active siblings in `burst_work/`; this row's branch created from origin/main@`515968e` at
  01:17:00Z; (c) code read 2026-12-13 (M): the push path force-pushes HEAD
  (`burst/supervisor.py:167-180`, push at `:176`) and on green posts
  `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then
  `READY <branch> <sha12>` with the sha from `git rev-parse HEAD` (`:530-538`, sha at
  `:532`, seen at `:537`, ready at `:538`); the claim call posts by/note (`:90-95`);
  `notes_of` drops the event `at` (`:102-106`); the row branch is `burst/<rid>` (`:465-480`);
  one parser/writer for the note kinds (`superleader/ready_note.py:48,65,107,133`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell,
  the chain legs named and the destroyed/NIC legs marked; (3) READY->LANDED as the open
  band (179 s, 3468 s] with the flip leg published separately as the 179 s point, never
  pooled with the band; (4) the wave239 batch table with lags recomputed in stdlib
  `datetime`; (5) first-try as a bounded negative sharpened by the payload's filled CHECK
  section; (6) findings; (7) >= 5 dated sources; (8) ranked lessons with the winner first;
  (9) brief CHECK, freshness tool and full suite run and pasted below; (10) READY note with
  branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at the freeze, is left unstaged per the seat precedent
  `studies/git43-wave233-landing-1212.md`); evidence table with row id + timestamps and
  stated freezes; >= 5 dated sources inside their classes; ranked conclusion with a named
  first step; brief CHECK >= 5; suite green. `tools/test_study_door.py` is absent in this
  clone (measured 2026-12-13: `tools/` holds `study_freshness_check.py` only), so FIRST-GO
  is discharged by this note in the file, as in the landed predecessors.

## Question

This seat (git43) was zeroed by the 00:00:00Z landing of its own fill1h row
t_261212225031b7424f, one of five seats zeroed in the 23:59:41Z-00:00:07Z wave. What does
the row's note chain prove now — claim, SEEN, READY at/by/sha, LANDED note sha/at — what is
the READY->LANDED latency this cut, was the row first-try, and what should the fleet do
first so the next wave is measured honestly and the zeroed seat is refilled fast?

Answer in its own terms: the chain closes on every leg that is relayed or git-provable, and
stays honestly open on exactly one leg — the READY second. The fill5e allocation relays
SEEN+READY todo instants + shas for the sibling seats git16 and git19 but none for git43,
so READY->LANDED is an open band (179 s, 3468 s] (tier B+M bounds: after the 23:02:12Z
pickup, before the 23:57:01Z squash), with the flip leg (squash -> LANDED note) a separable
point of 179 s. The squash half is git-provable (`cab6886`, blob `566b94a2` intact at HEAD,
ancestor exit 0); the payload at that blob has its CHECK output filled — the wave233 lesson
applied, unlike the wave222 payload it audited — while the pushed-tip sha it names only by
construction (first-added `79766c6bc3f4`, P) has a destroyed object. The row was first-try in
the FIX sense (exactly one squash names it, no FIX relayed). The one rule that decides what
to do first: relay the READY at/by/sha for every allocated seat in the fill brief, because
one seat's missing relay turned a point latency into a 3289 s-wide band while its siblings
in the same brief carried points.

## Evidence table — audited row t_261212225031b7424f

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:50:31Z (row-id digits `261212225031`; the landed payload states the same decode) | D + P | the row existed from that instant | when git43 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_261212225031b7424f` created from origin/main@`f27405c` at 2026-12-12T23:02:12Z (unix 1797116532), quoted by the landed payload `studies/git43-wave233-landing-1212.md` S4; the branch form `burst/<rid>` matches the code (`burst/supervisor.py:465-480`) | P | the burst claimed the row and opened the seat by 23:02:12Z, 701 s after filing | the hub claim note's own second (NIC — the board is gitignored and no live read is claimed); anything re-measurable — the branch is absent at freeze (E7) |
| E3 | Claim note (BURST-404 leg) | posted by the hub claim call (`burst/supervisor.py:90-95`); this row's brief was readable, so no 404-mirror wait applied to it; the mirror-404 state at this brief's freeze belongs to other rows (Other open rows) | M (code) + NIC (instance) | the claim carrier exists and is machine-written | the claim note's second and text |
| E4 | SEEN pytest line | `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` posted by the push path on green (`burst/supervisor.py:537`); the fill5e allocation for git43 relays no SEEN instant or tail (contrast git16/git19 in the same allocation list, SEEN+READY in todo 23:48:19Z/23:48:21Z, B) | M (code) + NIC (instant) | the SEEN carrier exists and is machine-written | the SEEN second, the pytest tail, the agent seconds and the model (NIC) |
| E5 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:532`; one writer in `superleader/ready_note.py:48,65`, parser at `:107`); at = NIC (no relay this cut); by = the push path (machine, M code); the pushed tip is the restating commit recorded by the push path's READY note (P, payload READY paragraph) and the payload names the first-added sha `79766c6bc3f4` (P) | M (code) + P (first-added sha) + NIC (at / pushed sha) | the row reached READY carrying the restating tip, and its first-added sha is recorded in the landed payload | the READY second; the pushed tip's sha (NIC — its object is absent, E7) |
| E6 | Builder commits / push count | the landed blob `566b94a2` (+354 -0) is the pushed bytes (M); builder commits >= 2 inferred from P (first-added + restating commit per the payload's own READY paragraph) with the upper bound NIC; push count >= 1 inferred from the single push-path push (`burst/supervisor.py:176,530-538`) with the upper bound NIC; the payload's CHECK output section IS filled at the landed blob (M == HEAD blob) | M + P + NIC | at least two builder commits and one push carried the squashed bytes; the readiness half inside the payload survived landing | any push after the first, any amend instant, the restating tip's sha (NIC) |
| E7 | Destroyed legs | 0 refs match `burst/t_261212225031b7424f` in `refs/heads` and `refs/remotes/origin` (`git for-each-ref` grep -> 0, measured 2026-12-13T01:18:55Z); `git cat-file -t 79766c6bc3f4` -> `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> 0 lines; the worktree absent from the 9 active siblings in `burst_work/` | M | every repo-side copy of the readiness half (branch, first-added object) was destroyed between the READY and this freeze | the delete instant and the deleter (NIC); the retention window's exact width (bounded in F4, not pointed) |
| E8 | Landed squash (LANDED sha) | `cab68867e45353a8d0350b647a635ca5c3a4fecb`, single parent `2dd8983`, child `ba8c4b8`, author == committer = the landing bot, committer `2026-12-12T18:57:01-05:00` = 2026-12-12T23:57:01Z, 1 file `studies/git43-wave233-landing-1212.md` +354 -0, blob `566b94a2f5b801be550645919f8b5411c32218bf` == blob at HEAD, `git merge-base --is-ancestor cab6886 HEAD` exit 0 | M | the row's payload, identity and single file; the lander rewrote the pushed tip (no kept branch, E7) | the builder head: the commit is lander-rewritten |
| E9 | LANDED note | sha `cab6886` (M for the sha), at 2026-12-13T00:00:00Z (B, allocation `done`) | B + M | the row left the seat at this instant and the note names the squash | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --oneline --grep t_261212225031b7424f` -> 1, `cab6886`); this fill5e brief relays no FIX for git43; the payload's two builder commits (first-added + restating, P) are pre-push-shape, not a FIX round | M + B | a bounded negative for a lead FIX round on this row | a FIX that produced no note and no new commit would still be invisible |
| E11 | Batch position | #4 of 5 in the wave239 group (squashes `e051b57` git16 23:55:32Z, `ff8bd8b` git19 23:55:44Z, `2dd8983` git12 23:56:30Z, subject 23:57:01Z, `ba8c4b8` git14 23:57:45Z — all tier M, 2026-12-12); #5 of 5 by done_at (tier B span 23:59:41Z-00:00:07Z, 26 s); group squash span 133 s; gap from the previous landing `2136e28` (23:41:11Z) 861 s; gap to the next `381a886` (2026-12-13T00:10:45Z) 780 s after the group's last squash | M + B | the row sat in a 5-commit all-study group squashed inside 133 s whose LANDED notes all landed inside 26 s | why the lander batched the five (NIC — no pass rule in this clone) |
| E12 | READY -> LANDED | BAND (179 s, 3468 s], open both ends in effect: READY is after the pickup 2026-12-12T23:02:12Z (P) and before the squash 23:57:01Z (M), LANDED note 2026-12-13T00:00:00Z (B); the flip leg alone is a POINT 179 s (squash -> LANDED), and pickup -> LANDED is a POINT 3468 s; width 3289 s = the pickup -> squash leg. The wave233 cut's 828 s point is quoted only for comparison, never pooled with this band | B + M + P | the latency's bounds this cut — the point form the last cut obtained is unavailable here because the relay omitted this seat's READY second | the READY note's hub-side text and second (NIC); the push count upper bound (E6) |
| E13 | Refill leg (this row) | seat zeroed 2026-12-13T00:00:00Z (B) -> probe1 00:06:24Z (384 s, B) -> probe2 00:08:38Z (134 s later, B, OPEN=0 identical) -> this row filed 00:11:19Z (D, 161 s after probe2, 679 s after the LANDED note) -> pickup 01:17:00Z (R, 3941 s after filing, 4620 s after the LANDED note) | D + B + R | the fill5e wave refiled this seat's row 161 s after the confirming probe; "restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by this filing | the trigger: which clock filed the row (NIC) |
| E14 | Payload intactness | blob `566b94a2` at `cab6886` == blob at HEAD; `git diff cab6886 HEAD -- studies/git43-wave233-landing-1212.md` = 0 lines by blob equality; `git merge-base --is-ancestor cab6886 HEAD` exit 0 | M | the lander squashed exactly the pushed bytes and nothing was lost after landing | equality against the first-added commit (`79766c6bc3f4` is not resolvable in this clone, E7) |
| E15 | After-LANDED context (never in this brief's counts) | the group itself continues one step (`ba8c4b8` git14, squash 23:57:45Z, done 00:00:07Z B); the next landing after the group is `381a886` git48-wave232 at 2026-12-13T00:10:45Z (M); HEAD at pickup is `515968e` git44-wave232 (M, 2026-12-13T01:10:19Z committer); scoped landed >= 1019 (cycle239, B) | M + B | the fleet kept draining after the subject landed | any hub instant for those rows beyond the git clocks |

Derived intervals for the audited row (tiers labelled; stdlib `datetime`, recomputed this
run, never inherited): filing (D, 2026-12-12T22:50:31Z) -> pickup (P, 23:02:12Z) = **701 s
(11m41s)**; pickup -> squash (P+M, 23:57:01Z) = **3289 s (54m49s)**; squash -> LANDED note
(M+B, 2026-12-13T00:00:00Z) = **179 s (2m59s)**; pickup -> LANDED = **3468 s (57m48s)**;
filing -> LANDED note = **4169 s (1h09m29s)** — the filing-to-flip form this seat uses for
ages. Pre-squash time is **95.71%** of the row age (3990 / 4169 = dispatch + pickup->squash).
READY->LANDED is published only as the band (179 s, 3468 s] (E12); the flip point 179 s is
published separately and is not a READY->LANDED value.

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **701** (11m41s) | 16.81% | D + P |
| work + queue (pre-squash): branch created -> squash (READY sits inside, NIC split) | **3289** (54m49s) | 78.89% | P + M |
| flip: squash -> LANDED note | **179** (2m59s) | 4.29% | M + B |
| total: filed -> LANDED | **4169** (1h09m29s) | 100% | D + B |

The last audited row (wave233's subject is this row; the row before it, wave222) aged
7125 s with an 86.05% pre-READY leg and a 2.01% flip. This row's age is **0.59x** that
(4169 / 7125); its pre-squash leg is 78.89% and its flip leg 4.29%, so the flip tail is not
where the age sits — but with READY NIC the pre-READY vs post-READY split inside the
3289 s leg cannot be measured this cut.

## The wave239 batch — 5 squashes in 133 s, 5 LANDED notes in 26 s, all study-class

Tier M squash stamps read from this clone (`git log --first-parent`) and converted to Z;
tier B `done_at` from this brief's allocation list; tier D filing from row-id digits. The
group is linear first-parent: each squash's parent is the previous group's squash (subject
parent `2dd8983` = git12, child `ba8c4b8` = git14), and the parent of the group's first
squash `e051b57` is `2136e28` (git13-wave231, 23:41:11Z), so no feed commit sits inside
the group.

| Pos (squash) | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | done gap (s) |
|---:|---|---|---|---|---|---|---:|---|
| 1 | git16 | study fill13 | t_2612122205123b52c8 | e051b57 | 2026-12-12T23:55:32Z | 2026-12-12T23:59:41Z | 249 | — |
| 2 | git19 | study fill11 | t_2612122219327d87a3 | ff8bd8b | 2026-12-12T23:55:44Z | 2026-12-12T23:59:48Z | 244 | 7 |
| 3 | git12 | study fill13 | t_261212220508345a88 | 2dd8983 | 2026-12-12T23:56:30Z | 2026-12-12T23:59:54Z | 204 | 6 |
| **4** | **git43 (this seat)** | **study fill1h** | **t_261212225031b7424f** | **cab6886** | **2026-12-12T23:57:01Z** | **2026-12-13T00:00:00Z** | **179** | **6** |
| 5 | git14 | study fill11 | t_2612122219286877cc | ba8c4b8 | 2026-12-12T23:57:45Z | 2026-12-13T00:00:07Z | 142 | 7 |

Group numbers, recomputed this run: squash span **133 s** (23:55:32Z -> 23:57:45Z),
inter-squash gaps 12 / 46 / 31 / 44 s; done_at span **26 s** (23:59:41Z -> 00:00:07Z),
inter-done gaps 7 / 6 / 6 / 7 s in the same order as the squashes; flip lags
**249 / 244 / 204 / 179 / 142 s**, mean **203.6 s** (n=5, tier M+B); gap from the previous
landing (`2136e28`, 23:41:11Z) **861 s**; gap to the next landing (`381a886` git48,
2026-12-13T00:10:45Z) **780 s** after the group's last squash. Payload mix (M, commit
subjects): **5 of 5 = 100% study-class** in the group. The two sibling seats whose READY
instants the brief relays give READY->LANDED points inside their flips' neighbourhood:
git16 READY 23:48:19Z (B) -> LANDED 23:59:41Z = 682 s, of which post-READY queue 433 s and
flip 249 s; git19 READY 23:48:21Z (B) -> LANDED 23:59:48Z = 687 s, queue 443 s, flip 244 s.
Those two points are quoted for comparison only and are not pooled with the subject's band.

## Findings

**F1 — READY->LANDED is a band this cut because the fill5e allocation relays no READY
second for git43, while relaying points for git16/git19 in the same list.** The wave233
cut closed a point (828 s) from a relayed READY second; this cut's allocation line for
git43 carries only `done 00:00:00Z [fill1h]` (B), so the honest form is the band
(179 s, 3468 s] with the 179 s flip as a separable point (E12). The mechanism is named in
code: `notes_of` drops the event `at` (`burst/supervisor.py:102-106`), so a READY second
that is not relayed into the brief at filing time is not recoverable from the clone.

**F2 — The audited payload applied the wave233 lesson: its CHECK output is filled at the
landed blob, unlike the wave222 payload the wave233 cut audited.** Blob `566b94a2` at
`cab6886` == blob at HEAD (M) carries a filled `## CHECK output` section and a READY
paragraph naming the first-added sha `79766c6bc3f4` recorded by the restating commit (P).
What still does not survive is the pushed tip itself: that sha is by construction the
restating commit, named only in the push path's READY note, and its object is destroyed
(E7). Self-contained-before-first-push closed the CHECK half; the pushed-tip sha remains
externally held.

**F3 — The wave239 flip lags (249/244/204/179/142 s, mean 203.6 s, n=5) are a batch
artifact, not a lander-speed series.** Five squashes landed inside 133 s and the five
LANDED notes inside 26 s, in the same order, with inter-done gaps of 7/6/6/7 s — the
pattern of sequential note posting after a batched squash pass. A pooled mean over the
five flips mixes queue position (early squashes wait longer for their note) with flip
speed; the subject's 179 s is position #4 of 5, not a trend point. The wave233 flip
(143 s) and the wave222 cohort (135-155 s) are quoted for comparison, never pooled.

**F4 — The retention window is per-branch; this cut's branch is dead by 4735 s after its
LANDED note.** At the 2026-12-13T01:18:55Z freeze the audited branch has 0 refs, its
first-added object is unresolvable, `fsck` empty, and its worktree absent from the 9 active
siblings (M, E7): dead by **4914 s** after its squash (23:57:01Z) and by **4735 s** after
its LANDED note (00:00:00Z). The prior cut's bound (dead by 2912 s after LANDED) and this
cut's bound (dead by 4735 s) differ per branch; no fixed timer is claimed.

**F5 — First-try in the FIX sense, with a NIC push-count upper bound and >= 2 builder
commits.** Exactly one landing squash names the row and this brief relays no FIX for
git43, so the bounded negative holds (E10). The payload's own READY paragraph proves the
two-commit pre-push shape (first-added + restating, P): builder commits >= 2, pushes >= 1
by the push path, upper bound NIC (E6). "First-try" here means no FIX round, not one
commit.

**F6 — The drain group is all-study (5 of 5 = 100%), unlike the wave233 group's mixed
3-of-4.** All five subjects are `SL-GOAL study` landing files (M, batch table). A land
rate or flip mean over this group measures study-row landing only; no class mix is hidden
inside the 203.6 s mean, but the batch artifact (F3) still forbids reading it as a series.

**F7 — The refill filed fast and picked up slow; the zero gap sits in pickup, not filing.**
LANDED 00:00:00Z -> probes 00:06:24Z/00:08:38Z (134 s apart, OPEN=0 identical, B) ->
filed 00:11:19Z (161 s after probe2, D) -> pickup 01:17:00Z (3941 s after filing, R).
The audited row's own dispatch leg was 701 s (P); this row's is 3941 s — n=1 each, not
pooled. "Restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by the filing
at 00:11:19Z; the seat's work started 4620 s after the flip that zeroed it.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill5e brief (t_261213001119361d65): five seats zeroed by done_at 23:59:41Z-00:00:07Z; leader probes 2026-12-13T00:06:24Z + 00:08:38Z OPEN=0 identical; audited row t_261212225031b7424f done 2026-12-13T00:00:00Z [fill1h]; git16 done 23:59:41Z SEEN+READY todo 23:48:19Z sha 6f1bdcf7034d [fill13]; git19 done 23:59:48Z SEEN+READY todo 23:48:21Z sha 46aa7004d889 [fill11]; scoped landed >= 1019 (cycle239); "restores open >= 50 and every-seat >= 1"; READY pending lander git50/git46 claimed + git23/git45/git48 todo (git23 recovered RED->READY 00:04:06Z); BURST rows on 404-mirror (fill10/13/11/5d/2d/1i/1j/4d) | 2026-12-13 | data (0d) | E4-E5, E9, E11-E13, E15; F1, F7; Other open rows |
| S2 | Landed squash `cab68867e45353a8d0350b647a635ca5c3a4fecb` (`git show -s`/`--stat`/`--numstat`/`rev-parse`, this clone): single parent `2dd8983`, child `ba8c4b8`, author == committer = the landing bot, committer `2026-12-12T18:57:01-05:00`, 1 file `studies/git43-wave233-landing-1212.md` +354 -0, blob `566b94a2` == blob at HEAD, ancestor exit 0 | 2026-12-12T23:57:01Z | tool/git (0d) | E8, E14; F2 |
| S3 | Absence measurements (this clone, read at the 2026-12-13T01:18:55Z freeze): `git for-each-ref` grep for `burst/t_261212225031b7424f` -> 0; `git cat-file -t 79766c6bc3f4` -> `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> 0 lines; `git log --all --oneline --grep t_261212225031b7424f` -> exactly 1; the worktree absent from the 9 active siblings in `burst_work/` | 2026-12-13T01:18:55Z | tool (0d) | E6-E7, E10; F2, F4, F5 |
| S4 | Pickup of the audited row 2026-12-12T23:02:12Z, quoted by the landed payload `studies/git43-wave233-landing-1212.md` S4 (its reflog note: branch created from origin/main@`f27405c` at unix 1797116532) | 2026-12-12T23:02:12Z | tool/git (0d) | E2, E12-E13; age decomposition |
| S5 | Landed payload `studies/git43-wave233-landing-1212.md` (the audited row's own vehicle, blob `566b94a2`): its filled `## CHECK output` section and its READY paragraph naming first-added sha `79766c6bc3f4` at the landed blob (P + M); its row-id decode line naming the 22:50:31Z filing (P) | 2026-12-12 | tool (0d) | E1, E5-E6; F2, F5 |
| S6 | Wave239 batch squashes (`git log --first-parent`, this clone): `e051b57` git16 23:55:32Z, `ff8bd8b` git19 23:55:44Z, `2dd8983` git12 23:56:30Z, `cab6886` git43 23:57:01Z, `ba8c4b8` git14 23:57:45Z (all 2026-12-12, -05:00 converted); neighbours `2136e28` git13 23:41:11Z and `381a886` git48 2026-12-13T00:10:45Z | 2026-12-12T23:55:32Z | tool/git (0d) | E11, E15; F3, F6; batch table |
| S7 | Push-path code read (this clone, 2026-12-13): the hub claim call (`burst/supervisor.py:90-95`); the push path force-pushes HEAD (`:167-180`, push at `:176`) and on green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>` (`:530-538`, sha from `git rev-parse HEAD` at `:532`); `notes_of` drops the event `at` (`:102-106`); the row branch is `burst/<rid>` (`:465-480`); one parser/writer for the note kinds (`superleader/ready_note.py:48,65,107,133`) | 2026-12-13 | tool (0d) | E3-E5; F1 |
| S8 | Prior audits for the point/flip/retention series (landed payloads in this clone): `studies/git43-wave233-landing-1212.md` (READY->LANDED point 828 s; flip 143 s; payload-empty-CHECK finding; retention dead by 2912 s after LANDED; dispatch 701 s) and `studies/git43-wave222-landing-1212.md` (tails 155/151/135 s, mean 147.0 s) | 2026-12-12 | tool (0d) | E12-E13; F1-F4, F7 |
| S9 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | E1, E13, E15; age decomposition |
| S10 | `tools/study_freshness_check.py` (60-day tool/model/API and 2-year method thresholds, reference from the Study date line) | 2026-12-13 (in tree) | tool (0d) | source age classes; CHECK |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-13 reference. Proven math (not counted as a source): every
duration, span, ratio, mean and class fraction above.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as this seat's prior cuts): **G** = moves the
goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** = measurability
created, or a wrong number prevented, on the next similar wave; **D** = decidable from
records that exist today; **C** = cost (5 = smallest); **N** = not an unchanged repeat of
a prior cut's ask (5 = new evidence this cut). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| **1** | **Relay the READY at/by/sha for every allocated seat in the fill brief.** This cut's brief relayed SEEN+READY todo instants + shas for git16/git19 and none for git43, turning this seat's READY->LANDED into a 3289 s-wide band while its siblings in the same list carried points (682 s, 687 s) (F1, E4-E5, E12). The carrier exists (`notes_of` drops `at`, `burst/supervisor.py:102-106`); the fix is a brief-template line, decidable today. Check that keeps it: a fill allocation line with no READY second/sha for a seat whose siblings carry them fails the study's own evidence table the day it is read. | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Report a batch's flips as a batch — squash span, done span, inter-gaps, order — never as a pooled series.** Wave239: squashes in 133 s, notes in 26 s at 7/6/6/7 s gaps, flips descending 249->142 s purely by queue position (F3). One rule: a flip lag is quoted with its batch position or not at all. | 3 | 5 | 5 | 5 | 5 | **23** |
| 3 | **Keep the payload CHECK-filled before the first push (done this cut), but never claim the pushed-tip sha from the payload.** The audited blob `566b94a2` carries its filled CHECK output and first-added sha (F2) — the wave222 failure closed — while the restating tip's sha remains NIC with a destroyed object (E5-E7). The lesson narrows to the tip sha, which is exactly why lesson 1 (relay it on the hub) outranks it. | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **State the retention window per branch, never pooled into one number.** This branch dead by 4735 s after LANDED at the 01:18:55Z freeze, the prior cut's by 2912 s; `fsck` empty both times (F4). Each landing study states its own bound beside its band, as this one does. | 2 | 4 | 5 | 5 | 4 | **20** |
| 5 | **Split the refill leg at filing: probe->filed is fast (161 s), filed->pickup is the slow leg (3941 s this cut vs 701 s for the audited row).** n=1 each, never pooled (F7, E13). "Restores every-seat >= 1" is discharged at filing; seat idle time is a pickup queue, measured only if the split is kept. | 4 | 3 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — relay the READY at/by/sha for every allocated seat.**
First executable step: (a) the fill-brief template that produced fill5e carries, per
allocated seat, the SEEN+READY todo instant and sha12 exactly as it already does for
git16/git19 — no new hub call, the values are on the row when the brief is written;
(b) the next landing study for this seat quotes the relayed READY second + sha12 into its
evidence table the day it reads the brief (this file's E5 is the NIC-shaped hole it
fills); (c) lessons 2-5 are reporting rules on the next landing studies, no code and no
new rule on the lander — a request to the lander owner belongs on the next burst code row
as a DECIDED line, never as a repeated note ask.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill5e brief, cited at its 2026-12-13T00:08:38Z probe and never
re-measured: READY pending lander — git50/git46 claimed + git23/git45/git48 todo (git23
recovered RED->READY at 2026-12-13T00:04:06Z); BURST rows claimed/todo on the 404-mirror
(fill10/13/11/5d/2d/1i/1j/4d briefs) — a claimed row whose brief is not readable waits for
BRIEF-MIRROR or a leader slice rather than rebuilding the brief; scoped landed >= 1019
(cycle239). None of these is this row's work and none is re-counted here.

## Risks

- Hub instants (the done_at 00:00:00Z, both probes, the sibling READY relays, other-open-rows,
  scoped landed) are brief-relayed, not read from a live board this run.
- Filing instants rest on the row-id decode (S9); every age and cohort leg inherits that
  proxy.
- The pickup (2026-12-12T23:02:12Z) is P-quoted from the landed predecessor payload's reflog
  note; if that file were not in-clone, the claim leg would be NIC.
- The READY second, the pushed-tip sha and the push-count upper bound are NIC (E5-E6), so
  "first-try" is a bounded negative, not a count, and READY->LANDED is a band, not a point.
- n=5 for the batch flip mean and n=1 each for the two dispatch legs; none is pooled with
  prior cuts' n as a trend.
- The retention bound (4735 s) rests on one freeze instant for this branch; the delete
  instant and the deleter are NIC.
- The pre-existing harness edit to `opencode.json` (present at the freeze before this row's
  first edit) is not this row's work and is left unstaged; `git status --porcelain` after
  this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git43-wave239-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave239-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git43-wave239-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- **G0 stand-down (Done-when 0):** `test -e studies/git43-wave239-landing-1212.md` ->
  absent before this file was written; `ls studies/ | grep -c wave239` -> `0`;
  `git log --all --oneline -- studies/git43-wave239-landing-1212.md | wc -l` -> `0`. PASS —
  nothing stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git43-wave239-landing-1212.md` -> `56`. PASS.
- **G2 freshness:** `python3 tools/study_freshness_check.py
  studies/git43-wave239-landing-1212.md` -> `studies/git43-wave239-landing-1212.md:
  dated=20 oldest=2026-12-10 reference=2026-12-13`, exit `0`, no STALE line. PASS.
- **G3 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`
  (measured on this working tree with this file present). PASS.
- **G4 git status (Done-when 2):** `git status --porcelain` -> ` M opencode.json` (the
  pre-existing harness session edit, present before this row's first edit and left unstaged
  per the seat precedent) plus `?? studies/git43-wave239-landing-1212.md`, which is the
  only file this row adds or commits. PASS.

Measured on this working tree and pasted verbatim; the restating commit on this row adds
the first-added sha to the READY note.

## READY

READY: branch `burst/t_261213001119361d65`; first-added sha `b7fc0e002fd0` (1 file,
recorded by this restating commit before the first push — the pushed tip is the restating
commit, whose sha12 the push path's READY note records, and the lander rewrites it on
landing). The brief CHECK, freshness tool and full-suite outputs above go on the row note
with the READY, per Done-when 3.
