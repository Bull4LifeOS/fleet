# git37 wave249 landing 2026-12-13: seat git37's fill20 row t_2612130039468170bd closes to a MEASURED READY->LANDED of 1735 s (1528 s queue + 207 s sweep), 2nd-shortest of the 9 fill20 rows whose READY/done seconds this brief carries (median 1780 s), at position 8 of 9 in a 121 s commit batch inside the tranche-2 sweep (done flips 02:00:00Z-02:01:02Z, 20 seats, tier B), its landed artefact (`8833b6d`, the wave241 study) reproducing its named CHECK numbers verbatim at this HEAD and recomputing 5 of 5 printed weighted scores exactly — while its claim/pulse leg and its separate SEEN second stay NIC, as they did for its predecessor

Study date: 2026-12-13 · Seat: git37 · Subject row: `t_2612130039468170bd`
(SL-GOAL fill20, cycle241 replacements — this seat's own just-landed row, hub
done 2026-12-13T02:00:48Z, landed as commit `8833b6d`) · This row:
`t_261213021037e23718` (SL-GOAL fill20b, cycle249 replacements, filed
2026-12-13T02:10:37Z decoded).

FILES: studies/git37-wave249-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git37-wave249-landing-1212.md` was absent in this worktree (`ls`
  exit 2) and `git log --all --oneline -- studies/git37-wave249-landing-1212.md`
  returned 0 lines, so no sibling row landed this file first. Sibling
  wave249 commits for other seats exist in ref space (`git log --all
  --grep=wave249` on git36/git39/git40 slugs, this run) — this seat's slug
  is untouched. This seat does not stand down.
- Brief CHECK red first (2026-12-13, before this write):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave249-landing-1212.md`
  exits 2 (no such file). The measured count on the READY note below is the
  green run.
- The subject row's landing is clean: exactly one `--all --grep` hit for the
  row id and exactly one commit touching the artefact path, one file in the
  commit, and this brief names no FIX round for git37. No
  brief-not-readable / BRIEF-MIRROR wait applies to this seat; the BURST
  404-mirror claimed rows are other rows, cited and not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration present before this row's first edit (`git status` at
  run start), never staged by this row.

## Freezes (stated, never smoothed)

- Subject row filed 2026-12-13T00:39:46Z (row-id decode, tier D).
- Subject SEEN+READY `todo` at 2026-12-13T01:31:53Z (tier B, this brief);
  landed commit committer 2026-12-13T01:57:21Z (tier M, `8833b6d`:
  `2026-12-12T20:57:21-05:00`); hub LANDED flip 2026-12-13T02:00:48Z (tier B).
- Tranche-2 sweep (tier B, this brief): the twenty allocated seats' done
  flips run 02:00:00Z-02:01:02Z (62 s span). The nine fill20 rows whose
  SEEN+READY seconds this brief carries committed 01:55:27Z-01:57:28Z
  (121 s span, tier M, this run) and flipped 02:00:02Z-02:00:53Z (tier B).
- Leader probes (tier B, this brief): 02:04:48Z and 02:07:27Z, OPEN=0 on the
  identical twenty-seat zero-set on each probe. Both probes follow this
  subject's flip (by 240 s and 399 s, F7).
- Clone HEAD freeze: `5134f49200b3c7dba49794e5ae25cb9c43a658cf`, committer
  2026-12-13T02:16:05Z (git, tier M). Audit run 2026-12-13 starting
  02:18:33Z (`date -u`, this run); baseline full suite at this HEAD before
  the first edit returned the counts carried in S9 below.
- This row filed 2026-12-13T02:10:37Z (decode, tier D) — 589 s after the
  subject's LANDED flip, which is why this study exists.
- Brief context at cycle249 (tier B, quoted not re-measured): READY1 pending
  git5 (READY 01:55:35Z, sole tranche-2 remainder at checker close); BURST
  rows claimed on 404-mirror (fill3g seats git1/git4/git21 plus fill20
  mirrors arriving); scoped landed >=1098 (cycle249); restore target
  open >=50 and every-seat >=1.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt`, FIRST-GO line, this checkout)
names `tools/test_study_door.py` as this note's check; that path does not
exist here (`ls` exits 2, this run), so per this seat's standing precedent
(`studies/git37-wave241-landing-1212.md:56-60`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill20b git37 allocation: audit this seat's own just-landed row
  `t_2612130039468170bd` (hub done 2026-12-13T02:00:48Z; SEEN+READY
  01:31:53Z) from hub row/note evidence to dated sources plus one ranked
  conclusion: its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try vs FIX-rounds, then >=5 dated sources and a ranked fleet
  lesson (first = do first). One new file, this slug; nothing else changes.
- **BEST:** extend this seat's own wave241 method rather than importing a
  sibling's form: verify the landing five ways from git, keep the two clocks
  apart, recompute every derived leg and the subject artefact's own printed
  scores from labelled inputs, then re-run the subject artefact's named
  CHECK commands at the current HEAD and grade its numbers separately from
  its prose — the exact re-run test the wave241 artefact applied to its
  predecessor and its own rank-2 rule demanded. The gap this cut fills:
  wave241 audited n=20 stated READY/done pairs; this brief carries READY
  seconds for only the 9 fill20 rows, so the cohort is stated at n=9 and the
  other 11 tranche-2 seats (other fills) are cited tier B, never pooled into
  a twenty-row claim this cut cannot compute. No new tool.
- **DATA:** measured this run at HEAD `5134f49` (committer 02:16:05Z on
  2026-12-13). Subject commit
  `8833b6d3fc7cdb8627ffe421e0ef9605ec02f9f3` (committer 01:57:21Z), parent
  `0812e98` (git34-wave241, measured), child `1bf5814` (git48-wave240, its
  parent measured as `8833b6d`), one file
  `studies/git37-wave241-landing-1212.md` +472/-0, blob
  `ffb2f616f7376d7a7717da6bfaa076de34e36241` identical at the commit, at
  `main` and at HEAD, empty diff to HEAD (0 bytes), ancestor of HEAD
  (exit 0), exactly one `--all --grep` hit and one path commit for the
  subject row, no `*003946*` ref surviving. The nine brief-carried fill20
  rows' commits located by row-id grep this run: span 01:55:27Z-01:57:28Z,
  subject at position 8 of 9. Subject artefact CHECK re-run at HEAD:
  `studies/git37-wave241-landing-1212.md` greps 39 date lines and freshens
  exit 0 with `dated=15 oldest=2026-12-12 reference=2026-12-13` — both
  verbatim against its in-blob READY line; its five printed weighted scores
  recompute 5/5 exact at weights 0.40/0.30/0.30 (this run); baseline suite
  at this HEAD before any edit: `5093 passed, 4 skipped, 312 xfailed`.
  Hub seconds come from this brief only — `notes_of` drops note `at`
  (`burst/supervisor.py:102`) — so every hub second is tier B. Row-id decode
  method: `tests/test_fill23_claim_to_land_1210.py` (Filing definition,
  read this run).
- **PLAN:** (1) stand-down + brief CHECK red; (2) five-way identity of
  `8833b6d` plus parent/child position and the nine-row cohort replay;
  (3) evidence table grading each chain leg, with NIC stated where the brief
  is silent (claim/pulse, separate SEEN, READY sha); (4) legs on labelled
  inputs (stdlib datetime, this run) and the fill20 cohort table at n=9;
  (5) re-run the subject artefact's CHECK numbers and recompute its printed
  weighted scores at this HEAD; (6) findings, scored ranked conclusion with
  a named winner, dated sources, Risks, CHECK + freshness + full suite;
  (7) reader + checker sub-agents for read-back and the run.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave249-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and NIC cells named, LANDED second 02:00:48Z (B) with
  landing sha `8833b6d…` identified five ways (M); READY->LANDED stated as
  the measured 1735 s (B,M,B) decomposed 1528 s + 207 s; first-try graded on
  counted evidence; subject artefact CHECK numbers re-run and graded
  numbers-vs-prose including its printed weighted scores; >=5 dated sources
  inside thresholds (freshness exit 0); ranked conclusion winner first; n=9
  cohort limit stated, never pooled to twenty; every commit this row makes
  touches this one studies file only and `git status --porcelain` then shows
  nothing but the pre-existing harness `opencode.json` edit, never staged;
  full suite green with its count on the RESULT line.

## Question

The subject row is this seat's own fill20 row, filed 2026-12-13T00:39:46Z (D),
SEEN+READY 2026-12-13T01:31:53Z (B), committed 01:57:21Z (M) at position 8 of
9 in the brief-carried fill20 batch, flipped done 02:00:48Z (B) inside the
tranche-2 sweep. What is its honest note chain, what is its READY->LANDED,
was it first-try, does the artefact it landed survive the re-run test its own
text prescribes — and what does a 1528 s queue against a 207 s sweep say
about reading this drain?

Answer, up front: the landing is on main, verified five ways (F1); the chain
is complete from SEEN+READY onward but its claim/pulse leg and its separate
SEEN second are NIC for this seat in this brief (F2); **READY->LANDED is a
measured 1735 s, decomposing as 1528 s READY->commit queue plus a 207 s
commit->note sweep**, so a commit->note-only budget understates this row's
wait 8.4x (F3); **first-try** on counted evidence (F4); across the nine
brief-carried rows the commit order and hub-done order are identical and the
READY order differs only inside one tied second (git31/git36, both
01:30:57Z), while the queue term is a narrow 97 s band and the sweep a 70 s
band, so git37's 2nd-shortest total is batch position, not seat performance
(F5); the subject artefact's CHECK numbers reproduce verbatim at this HEAD
(grep, freshness and suite counts identical) and all five of its printed
weighted scores recompute exactly (F6); and both leader probes follow this
flip (+240 s, +399 s), so both are consistent observation probes (F7).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `5134f49`,
freeze 02:16:05Z on 2026-12-13), **B** (brief-relayed: this row's fill20b
brief; the hub board is not in this clone), **D** (derived: row-id
first-12-digits YYMMDDHHMMSS UTC decode per
`tests/test_fill23_claim_to_land_1210.py`, Filing definition, or stdlib
`datetime` subtraction on labelled inputs, computed this run), **B-text**
(quoted by a file inside this clone) or **NIC** (searched for, not found;
never interpolated). Two clocks are kept apart: `commit_at` (committer UTC,
M) and `note_at` (hub note, B). Landing identity is tested five ways:
`--all --grep` hit count, `git show` stat, parent/child chain,
`merge-base --is-ancestor`, and blob equality commit vs HEAD.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612130039468170bd` (digits `261213003946`) | 2026-12-13T00:39:46Z | D (decode) | Filing clock; also the wave241 study's own row (B-text, subject artefact header) | Claim time or claimant |
| 2 | Claim / BURST-404 / BRIEF-MIRROR / pulse flip to todo | **not stated for this seat in this brief** (allocation line states only SEEN+READY; BURST 404-mirror rows named are other seats') | NIC | Only that the row was todo by row 3 | Any split of the 3127 s filed->READY leg into queue vs work |
| 3 | SEEN note (`SEEN: pytest on the branch: …`, produced at `burst/supervisor.py:537`) | not separated from READY; brief states one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 01:31:53Z | The SEEN's own second |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present, 5-part (`studies/git37-wave241-landing-1212.md:54-119`) | B-text (in blob) | The landed attempt carried the FIRST-GO note | That the kit's named door test ran — `tools/test_study_door.py` absent (this run) |
| 5 | READY note (at/by/sha) | **at 2026-12-13T01:31:53Z** (B); by the git37 seat; branch `burst/t_2612130039468170bd`; READY-named sha **not carried in the artefact by design** (subject artefact READY section) | B (at) / NIC (sha) | The row self-flagged READY 1528 s before its landed commit | The pre-squash branch tip it named |
| 6 | FIX round(s) after READY | none named in this brief for git37; exactly one `--all --grep` hit and one path commit in the clone (M) | B negative / M negative | No hold condition fired at the 02:16:05Z freeze | A hub-side FIX stream — unpublished in this clone; see F4 |
| 7 | Landed commit naming seat git37 + row id | **`8833b6d3fc7cdb8627ffe421e0ef9605ec02f9f3`**, committer 2026-12-13T01:57:21Z, parent `0812e98…` (git34-wave241), child `1bf5814…` (git48-wave240, parent = this sha), cohort position 8 of 9, one file +472/-0 | M | This batch's landing commit for this row exists in the clone; position pinned by the parent/child chain and the nine-row replay, not by clock proximity | Any note-leg second |
| 8 | Squash equivalence | blob `ffb2f616f7376d7a7717da6bfaa076de34e36241` identical at `8833b6d:`, at `main:` and at `HEAD:`; diff to HEAD 0 bytes; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed | That no later row re-touched the file (one path commit, row 6) |
| 9 | Pre-land seat branch | no `*003946*` ref survives (`for-each-ref`, this run) | M (absence) | The seat branch was pruned after the squash | The pre-squash tip — NIC, and by the artefact's own handoff design unrecoverable from the blob |
| 10 | Hub LANDED flip | 2026-12-13T02:00:48Z | B (brief) | Position on the hub clock; commit->note 207 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha/at | hub-side note not in clone; the commit it recorded is `8833b6d…` | NIC (note) / M (commit) | The sha a LANDED note for this row must have recorded is pinned five ways | The note's own text |
| 12 | Landing-time suite for the subject | in-blob `5093 passed, 4 skipped, 312 xfailed` (subject artefact READY section, its HEAD `515968e`); baseline re-run at HEAD `5134f49` this run: `5093 passed, 4 skipped, 312 xfailed` (S9) | B-text / M (re-run) | The row landed green at its freeze, and identical counts reproduce at this HEAD — stability across every landing between the two HEADs (F6) | A count at any other commit |
| 13 | Leader OPEN=0 probes | 02:04:48Z (240 s **after** this flip) and 02:07:27Z (399 s after) | B | The seat was zeroed by the tranche-2 sweep; both probes can observe this row's flip (F7) | The probes' scope beyond the twenty listed seats |
| 14 | Audit freeze for this study | HEAD `5134f49` committer 2026-12-13T02:16:05Z; audit run from 02:18:33Z | M | The state every M cell above was read at | Any hub-side state after 02:01:02Z (last stated flip) |

Read strictly: rows 7-8 are the strongest facts (M). Row 2 is again the
weakest cell in this seat's chain — this brief states pulse seconds for no
seat in the git37 allocation line, so the 3127 s filed->READY leg cannot be
split for this row (F2, rule 1 below).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 3/5) | 3127 s (52m07s) | D -> hub note (B) | D; claim + pulse + work inseparable (row 2 NIC) — 64.3% of filed->LANDED |
| SEEN+READY -> landed commit (5 -> 7) | **1528 s (25m28s)** | hub note (B) -> committer (M) | D; lander queue until the batched landing |
| landed commit -> LANDED note (7 -> 10) | **207 s (3m27s)** | committer (M) -> hub note (B) | D; the sweep leg at cohort position 8 of 9 |
| **READY -> LANDED (total, 5 -> 10)** | **1735 s (28m55s)** | hub note (B) -> hub note (B) | **measured** — both seconds stated in the brief, commit between them (M) |
| filed -> landed commit (1 -> 7) | 4655 s (1h17m35s) | D -> committer (M) | D |
| filed -> LANDED note (1 -> 10) | 4862 s (1h21m02s) | D -> hub note (B) | D; a total, not a work time |
| LANDED note -> probe 02:04:48Z (10 -> 13) | 240 s | hub note (B) -> hub probe (B) | D; exact, probe second stated |
| LANDED note -> probe 02:07:27Z | 399 s | hub note (B) -> hub probe (B) | D; exact |
| LANDED note -> this row filed (10 -> refill) | 589 s | hub note (B) -> D | D; seat-zero -> refill reaction for the wave249 cycle |
| landed commit -> clone HEAD committer (02:16:05Z) | 1124 s (18m44s) | committer (M) -> committer (M) | M-derived; a mirror-lag ceiling only |

## The fill20 cohort at n=9 — one batch, two narrow bands (M commits; hub seconds B)

This brief carries SEEN+READY and done seconds for the nine fill20 seats
(git31, git32, git34, git36, git37, git38, git39, git40, git41) and tranche-2
done seconds for twenty seats across fills. Only the nine are computable
here; the other eleven are cited tier B and never pooled. Computed this run
on the brief seconds and the measured commits:

1. **Commit order = hub-done order, 9/9; READY order differs only inside one
   tied second.** git31 and git36 both READY'd at 01:30:57Z (tier B); the
   commit clock (01:56:34Z vs 01:56:49Z) and the done clock (02:00:35Z vs
   02:00:38Z) both place git31 first. Of 36 pairs: 35 strictly concordant on
   all three clocks, 1 pair READY-tied and resolved identically on the other
   two. git37 sits 8th on every clock.
2. **Both terms are narrow bands this time; the queue dominates the total.**
   READY->commit runs 1492-1589 s (97 s spread, median 1545 s) and
   commit->note runs 205-275 s (70 s band, median 241 s), against totals of
   1697-1864 s (median 1780 s). git37: queue 1528 s, sweep 207 s (second-
   narrowest sweep of the nine), total 1735 s — 2nd-shortest, 45 s below the
   median, 38 s above git38's 1697 s. Nothing seat-specific is needed: in a
   batch whose commits land within 121 s, totals inherit READY-second
   spacing (here only 218 s from first READY 01:28:58Z to last 01:32:36Z).
3. **Contrast with the predecessor wave, stated not pooled.** Wave241's
   twenty rows showed a 745 s queue spread collapsing toward the batch end;
   this nine-row batch shows the queue already compressed (97 s) because the
   READYs themselves cluster in 218 s. The sweep-only understatement grows
   accordingly: 1735/207 = 8.4x for this row (wave241 subject: 3.8x). A
   commit->note budget reads the batch's tail, never its wait.

Per-row queue/sweep/total (s, computed this run; READY and done tier B,
commit tier M), ordered by READY:

| Seat | READY | Commit | Done | Queue | Sweep | Total |
|---|---|---|---|---|---|---|
| git40 | 01:28:58Z | 01:55:27Z | 02:00:02Z | 1589 | 275 | 1864 |
| git32 | 01:29:39Z | 01:55:46Z | 02:00:11Z | 1567 | 265 | 1832 |
| git41 | 01:30:09Z | 01:55:54Z | 02:00:19Z | 1545 | 265 | 1810 |
| git39 | 01:30:53Z | 01:56:30Z | 02:00:33Z | 1537 | 243 | 1780 |
| git36 | 01:30:57Z | 01:56:49Z | 02:00:38Z | 1552 | 229 | 1781 |
| git31 | 01:30:57Z | 01:56:34Z | 02:00:35Z | 1537 | 241 | 1778 |
| git34 | 01:31:30Z | 01:57:16Z | 02:00:45Z | 1546 | 209 | 1755 |
| **git37** | **01:31:53Z** | **01:57:21Z** | **02:00:48Z** | **1528** | **207** | **1735** |
| git38 | 01:32:36Z | 01:57:28Z | 02:00:53Z | 1492 | 205 | 1697 |

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_2612130039468170bd` returns exactly one commit (this
run, HEAD `5134f49`); `git show` gives one file,
`studies/git37-wave241-landing-1212.md` +472/-0, parent `0812e98`;
`git show` on the child `1bf5814` names `8833b6d…` as its parent (its
committer 01:57:24Z, 3 s after the subject's), and the nine-row replay pins
cohort position 8 of 9 from the object graph; `merge-base --is-ancestor
8833b6d HEAD` exits 0, as does ancestry from `main`; blob `ffb2f616…` is
identical at the landed sha, at `main` and at HEAD with an empty diff.
PASS-ID, not PARTIAL-NOTE. Mirror-lag ceiling: the commit was in this clone
by the HEAD committer freeze 02:16:05Z, bounding lag at <= 1124 s — stated
as a ceiling, not a point.

F2. **The chain is complete from SEEN+READY onward; exactly two time legs
stay NIC, and both are this seat's cells.** (a) The claim/pulse second: this
brief states no claim or pulse second for git37, so the 3127 s
filed->READY leg is an undifferentiated queue-plus-work total. (b) The
separate SEEN second: the brief states one combined `SEEN+READY` second for
every seat, so the SEEN the supervisor posts at `burst/supervisor.py:537`
immediately before its READY at :538 has no own second anywhere. Every other
time leg is stamped: filed (D), SEEN+READY (B), commit (M), LANDED (B). The
READY-named sha additionally stays NIC by the artefact's own handoff design
(row 5). Same two NIC cells as the predecessor audit — the gap is standing,
not one brief's omission.

F3. **READY->LANDED is a measured 1735 s; the queue is 88.1% of it.** 1528 s
READY->commit + 207 s commit->LANDED note = 1735 s, no interior NIC leg.
Across the nine stated pairs (this run): queue term [1492 s, 1589 s], sweep
[205 s, 275 s] — a 70 s band against the queue's 97 s spread — total
[1697 s, 1864 s], median 1780 s. A budget built on commit->note alone
understates this row's wait 8.4x (1735/207 = 8.38) and the cohort's first
row's wait 6.8x (1864/275). The longer the lander batch waits for its
window, the worse a sweep-only figure lies; here the wait is the figure.

F4. **First-try, evidenced on counted negatives.** One mainline commit names
the row id (M); one commit touches the artefact path (M); no surviving
`burst/t_2612130039468170bd` ref and no salvage commit (M absence); the brief
names no FIX round for git37 — its allocation line carries a single
SEEN+READY second (B negative for this seat); the artefact carries one
STUDY note and no FIX round of its own (B-text); its in-blob suite line
records green at landing (row 12). Stated limit, as the subject artefact
stated its own: the hub FIX-note stream is unpublished in this clone, so "no
FIX was ever posted" is stronger than this file claims — what is counted is
that no FIX left a second commit, a salvage, or a named hold for this seat.

F5. **In a batched landing, totals track batch position, not seats.** The
table above: commit order = done order 9/9, READY order identical outside
the git31/git36 tied second (35/36 strictly concordant pairs, 1 READY-tied);
queue confined to a 97 s band while READY seconds span 218 s and commits
span 121 s. git37 — 8th to READY, 2nd-shortest total — differs from git38
(1697 s) by a 38 s total gap on a 43 s READY gap (queue +36 s, sweep +2 s).
The honest unit of comparison is the batch position, never the seat, on a
single wave — and at n=9 with READY seconds carried for one fill only, no
twenty-row order claim is made here.

F6. **The subject artefact's CHECK numbers reproduce verbatim, and its
printed scores are clean this time.** Re-run at HEAD `5134f49` this run:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git37-wave241-landing-1212.md` = 39 date lines — exactly the value
its READY section recorded. The freshness tool on it exits 0 and prints the
identical summary it quoted (`dated=15 oldest=2026-12-12
reference=2026-12-13`). Recomputing its five printed weighted scores from
its printed inputs at weights 0.40/0.30/0.30 (subject artefact ranked
table), this run: 4.70 / 4.60 / 4.40 / 4.30 / 4.00 all recompute exactly —
no misprint, unlike its own predecessor's rule-3 cell. The baseline suite
at this HEAD returns `5093 passed, 4 skipped, 312 xfailed`, identical
counts to its in-blob line at its own HEAD (row 12). Grade: CHECK output 2
of 2 reproduced verbatim, printed scores 5 of 5 exact.

F7. **Both probes follow this flip.** 02:04:48Z is 240 s after the
02:00:48Z flip and 02:07:27Z is 399 s after it, so either probe can be this
sweep's observation probe, and the two probes' identical OPEN=0 result on
the same twenty-seat zero-set is a consistent double observation, not a
race against the sweep. Scope limit: the brief states the zero-set as the
twenty allocated seats; open counts beyond them are not re-measured here.

F8. **Other open rows at freeze, cited honestly.** READY1 pending git5
(READY 01:55:35Z), the BURST rows claimed on 404-mirror, scoped landed
>=1098 (cycle249), and the restore target open >=50 / every-seat >=1 are
brief tier B and are not re-measured here. This row's own brief is readable,
so no BRIEF-MIRROR wait applies to this seat.

## Ranked conclusion (first = do first)

Weights inherited unchanged from this seat's wave241 audit so scores stay
comparable across the seat's line (`studies/git37-wave241-landing-1212.md`
ranked table): comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt
today), measurability 0.30. Scores 1-5, justified by F1-F8 — with every
weighted cell recomputed from its printed inputs this run (the F6 lesson
applied to this table itself).

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Export per-row clock seconds at landing — claim/pulse, SEEN and READY as separate fields, not one combined second** — in the landing pass (`superleader/landing_process.py` `RowResult` :347 carries row/branch/sha but no timestamp, re-read this run) with a test asserting the fields emit per row (red first, then green). This cut proves the payoff persists: with READY, commit and LANDED seconds stated, F3/F5 are arithmetic across the batch, and the two time cells still NIC for this seat (F2) are exactly a missing pulse second and the combined SEEN+READY second — the same two cells NIC in the predecessor audit. The standing rule of this seat's line, carried from wave218 through wave241 into this cut | 5 | 4 | 5 | **4.70** |
| 2 | **Re-run a landed artefact's named CHECK commands at the audit HEAD and recompute its printed scores, grading numbers separately from prose** — re-applied here: grep 39 and the identical freshness summary reproduce verbatim at HEAD `5134f49` (F6), and recomputing the subject's five weighted cells confirms 5/5 exact — the clean counterpart to the predecessor's one misprint. Cheap, no code change, and the only test that separates a measured artefact from a placeholder one | 4 | 5 | 5 | **4.60** |
| 3 | **Budget READY->LANDED as queue + sweep and publish both spans beside any offset** — measured here 1528 s + 207 s = 1735 s (F3); cohort-wide the queue holds [1492 s, 1589 s] and the sweep [205 s, 275 s]. A commit->note-only SLA understates this row 8.4x and the cohort's first row 6.8x. Depends on rule 1's export for per-row queue terms beyond brief-carried seconds, hence ranked below it | 5 | 4 | 4 | **4.40** |
| 4 | **Compare rows by batch position (or fill), never seat-by-seat on one wave** — commit/done orders identical 9/9, READY identical outside one tied second (F5); git37's 1735 s vs git38's 1697 s rides on a 43 s READY gap (queue +36 s, sweep +2 s). Publish READY position beside any per-seat latency, and state n when a brief carries seconds for one fill only | 4 | 5 | 4 | **4.30** |
| 5 | **Verify the landed sha five ways before writing any chain cell** — grep count, stat, parent/child, ancestor, blob equality (F1). The READY-named pre-squash sha stays NIC by this seat's own artefact design (row 5), so identity rests on the object graph | 4 | 5 | 3 | **4.00** |

**Winner: rule 1, executed first.** Rules 2-5 are all executable today on
brief-carried seconds and are ordered behind it only because rule 1 is what
makes them readouts instead of replays on the next drain whose brief omits a
second — as this brief omitted git37's pulse second, for the second
consecutive audit on this seat. First executable step (no code in this study
row, which may touch only its one studies file): extend `RowResult` emission
in the landing pass with `claim_at`, `seen_at`, `ready_at`, `landed_sha`,
`landed_at` per row; its test feeds a two-row queue with a combined
SEEN+READY note and asserts the emitted record separates the seconds or
fails red naming the combined field. Check: `python3 -m pytest -q` (full
suite) plus the new test file's own run.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill20b brief (git37 allocation: subject row done at 02:00:48Z; SEEN+READY 01:31:53Z; nine fill20 allocations with READY/done seconds; tranche-2 sweep done span 02:00:00Z-02:01:02Z over twenty seats; probes 02:04:48Z and 02:07:27Z OPEN=0; git5 READY1 pending; scoped landed >=1098 cycle249) | 2026-12-13 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `5134f49` (committer freeze 02:16:05Z): five-way identity of `8833b6d`, parent `0812e98`, child `1bf5814` naming `8833b6d` as parent, blob equality at commit/main/HEAD, empty diff, ancestor checks, one-hit grep counts, no surviving `*003946*` ref, stand-down probes, UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed artefact `studies/git37-wave241-landing-1212.md` (commit `8833b6d`, committer 01:57:21Z that day, +472/-0): STUDY note, evidence table, legs, ranked table and READY section carrying no self-sha by design; its CHECK numbers and printed scores re-graded in F6 | 2026-12-13 | tool (within 60d) |
| S4 | Subject's predecessor artefact `studies/git37-wave231-landing-1212.md` read at HEAD this run via the subject's citations: the seat-line method (five-way identity, two clocks, re-run-the-CHECK grading) this cut extends | 2026-12-13 | tool (within 60d) |
| S5 | Fill20 cohort replay this run: the nine allocated rows' commits located by row-id grep at HEAD `5134f49`, committer span 01:55:27Z-01:57:28Z, subject at position 8 of 9; per-row queue/sweep/total computed from S1 seconds against these commits | 2026-12-13 | measured (within 60d) |
| S6 | `burst/supervisor.py` lines 102, 537-538 (read at HEAD this run): `notes_of` drops note `at`; the SEEN note text posted immediately before the READY note form, only when the branch test count is zero | 2026-12-13 | tool (within 60d) |
| S7 | `superleader/landing_process.py` line 347 (read at HEAD this run): `RowResult` carries no timestamp, the gap rule 1 extends | 2026-12-13 | tool (within 60d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py` Filing definition (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method used for every D filing clock in this file | 2026-12-12 | method (within 2y) |
| S9 | Baseline full-suite run at HEAD `5134f49` before any edit this row made: `5093 passed, 4 skipped, 312 xfailed` (exit 0) — graded against the subject artefact's in-blob landing-time line in F6 | 2026-12-13 | measured (within 60d) |
| S10 | `tools/study_freshness_check.py` header lines 2-8 (read at HEAD this run): the dated-source definition and 60-day / 2-year freshness thresholds used for the age classes above, plus `burst/KIT_PREAMBLE.txt` FIRST-GO line recording the absent study-door test | 2026-12-13 | tool (within 60d) |

Ten dated sources; tool sources S3, S4, S6, S7 and S10 are within 60 days of
the 2026-12-13 reference, measured sources S2, S5 and S9 are this run,
brief-stated S1 is this cycle, method source S8 within 2 years. No Sources
line above carries a date different from its column date: measurement
strings from re-runs live in F6 and CHECK, per the subject artefact's own
rank-2 rule. Hub seconds are brief tier B (S1); nothing hub-side was
re-measured in this clone and no number above rests on an invented
timestamp.

## Risks

- Every hub second is brief tier B; the 1735 s is arithmetic on two stated
  seconds (01:31:53Z, 02:00:48Z) with the measured commit between them, not
  a hub replay. If a hub export disagrees with either, F3 and rules 1/3
  must be re-issued, not patched.
- Row 2 (claim/pulse) is NIC for this seat: the 3127 s filed->READY leg mixes
  queue wait, claim reaction and build with no carrier to split it, and the
  64.3% share in the legs table inherits that limit.
- The SEEN second is combined with READY (row 3): supervisor code order
  (`burst/supervisor.py:537-538`) posts SEEN immediately before READY, so the
  combined second bounds the SEEN-to-READY gap at >= 0 s and nothing tighter
  is claimed.
- First-try (F4) rests on counted negatives in-clone plus a brief negative;
  the hub FIX-note stream is unpublished here, so a FIX that left no commit
  would be invisible to this audit — stated, not smoothed.
- The cohort reading (F5) is n=9 inside one fill of one sweep; the other
  eleven tranche-2 seats' READY seconds are not carried in this brief, so
  no twenty-row order or band claim is made — generalising "queue stays in
  a ~100 s band" beyond this batch needs rule 1's export.
- The probe legs (F7) assume the brief's probe seconds are exact as stated;
  if either probe second is itself minute-rounded on the hub, the +240 s /
  +399 s legs degrade to bounds — the ordering (both probes after this flip)
  survives any rounding under 240 s, and does not survive a larger one.
- Other-open-row states (git5 READY1 pending, BURST 404-mirror claims,
  scoped landed >=1098, open >=50 target) are brief tier B at cycle249.

## FILES

studies/git37-wave249-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave249-landing-1212.md`
  — red first (exit 2, no file, this run); green count carried on the READY
  note below (floor >= 5); re-measured after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave249-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Subject-artefact re-runs (detail in F6): brief CHECK and freshness on
  `studies/git37-wave241-landing-1212.md` at HEAD `5134f49`, values in F6 —
  the numbers-vs-prose grade, including its printed weighted scores.
- Full suite: `python3 -m pytest -q` — last line carried on the RESULT line.
  The count is invariant to this file: the baseline run at this HEAD before
  this row's first edit returned `5093 passed, 4 skipped, 312 xfailed`, and every run
  after it must return identical counts or the difference is named.
- `git status --porcelain` — shows only this studies file added by this row
  plus the pre-existing unstaged harness `opencode.json` edit, never staged;
  every commit this row makes touches this one studies file only
  (`git show --stat`, per commit).

## READY

READY: branch `burst/t_261213021037e23718`; evidence commit: the first commit
that adds this file — its sha is recorded on the row note at READY time, never
inside this file (this seat's standing form, subject artefact READY section). One
new file: `studies/git37-wave249-landing-1212.md`.

CHECK output (measured 2026-12-13, re-run after this restatement): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave249-landing-1212.md`
= 37 (exit 0, floor >= 5, re-measured after this restatement);
freshness
`python3 tools/study_freshness_check.py studies/git37-wave249-landing-1212.md`
= exit 0, `dated=11 oldest=2026-12-12 reference=2026-12-13`; full suite `python3 -m pytest -q` counts:
`5093 passed, 4 skipped, 312 xfailed` (baseline at HEAD `5134f49` before any
edit; final run carried on the RESULT line). `git status --porcelain` then shows
only this studies file added by this row plus the pre-existing unstaged
harness `opencode.json` edit, never staged; every commit this row made touches
this one studies file only.
