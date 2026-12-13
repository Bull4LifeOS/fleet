# git37 wave241 landing 2026-12-13: seat git37's fill11 row t_2612122219425b626d closes to a MEASURED READY->LANDED of 905 s (668 s queue + 237 s sweep), 18th of 20 commits in a 125 s drain whose READY order, commit order and hub-done order are identical 20/20, 148 s below the 1053 s median, while its claim/pulse leg and its separate SEEN second stay NIC and its landed artefact's CHECK numbers reproduce verbatim at HEAD — except one weighted score in its own ranked table that recomputes 0.20 low

Study date: 2026-12-13 · Seat: git37 · Subject row: `t_2612122219425b626d`
(SL-GOAL fill11, cycle231 replacements — this seat's own just-landed row, hub
done 2026-12-13T00:31:34Z, landed as commit `49e1b2f`) · This row:
`t_2612130039468170bd` (SL-GOAL fill20, cycle241 replacements, filed
2026-12-13T00:39:46Z decoded).

FILES: studies/git37-wave241-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git37-wave241-landing-1212.md` was absent in this worktree (`ls`
  exit 2) and `git log --all --oneline -- studies/git37-wave241-landing-1212.md`
  returned 0 lines, so no sibling row landed this file first. This seat does
  not stand down.
- Brief CHECK red first (2026-12-13, before this write):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave241-landing-1212.md`
  exits 2 (no such file). The measured count on the READY note below is the
  green run.
- The subject row's landing is clean: exactly one `--all --grep` hit for the
  row id and exactly one commit touching the artefact path, one file in the
  commit, and this brief names no FIX round for git37 (the FIX round it names
  is git23's, a sibling row). No brief-not-readable / BRIEF-MIRROR wait
  applies to this seat; the BURST 404-mirror claimed rows are other rows,
  cited and not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration present before this row's first edit (`git status` at
  run start), never staged by this row.

## Freezes (stated, never smoothed)

- Subject row filed 2026-12-12T22:19:42Z (row-id decode, tier D).
- Subject SEEN+READY `todo` at 2026-12-13T00:16:29Z (tier B, this brief);
  landed commit committer 2026-12-13T00:27:37Z (tier M, `49e1b2f`:
  `2026-12-12T19:27:37-05:00`); hub LANDED flip 2026-12-13T00:31:34Z (tier B).
- Wave241 drain, git clock (tier M): the twenty allocated rows' commits run
  2026-12-13T00:25:43Z-00:27:48Z (125 s span, this run). Hub clock (tier B):
  flips 00:29:57Z-00:31:39Z (102 s span), twenty seats stated.
- Leader probes (tier B, this brief): 00:33:53Z and 00:36:34Z, OPEN=0 on each
  of the twenty allocated seats, identical. Both probes follow this subject's
  flip (by 139 s and 300 s, F7).
- Clone HEAD freeze: `515968e353b54325358e1757e39c21c7df61283f`, committer
  2026-12-13T01:10:19Z (git, tier M). Audit run 2026-12-13T01:18Z (`date -u`,
  this run); baseline full suite at this HEAD before the first edit returned
  the counts carried in S9 below.
- This row filed 2026-12-13T00:39:46Z (decode, tier D) — 492 s after the
  subject's LANDED flip, which is why this study exists.
- Brief context at the 00:36:34Z probe (tier B, quoted not re-measured):
  todo-READY pending lander git15 and git42; BURST rows claimed on 404-mirror
  (fill5e/fill1i/fill7d briefs, mirrors arriving); scoped landed >=1046
  (cycle241); restore target open >=50 and every-seat >=1.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`, this checkout) names
`tools/test_study_door.py` as this note's check; that path does not exist here
(`ls` exits 2, this run), so per this seat's standing precedent
(`studies/git37-wave231-landing-1212.md:76-81`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill20 git37 allocation: audit this seat's own just-landed row
  `t_2612122219425b626d` (hub done 2026-12-13T00:31:34Z; SEEN+READY
  00:16:29Z) from hub row/note evidence to dated sources plus one ranked
  conclusion: its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try vs FIX-rounds, then >=5 dated sources and a ranked fleet
  lesson (first = do first). One new file, this slug; nothing else changes.
- **BEST:** extend this seat's own wave231 method rather than importing a
  sibling's cohort-first form: verify the landing five ways from git, keep
  the two clocks apart, recompute every derived leg and the subject
  artefact's own printed scores from labelled inputs, then re-run the subject
  artefact's named CHECK commands at the current HEAD and grade its numbers
  separately from its prose — the exact test the wave231 artefact applied to
  its predecessor and the one its own rank-2 rule demanded. The gap this cut
  fills: wave241 is the first drain on this seat's line with n=20 stated
  READY/done pairs plus a measured commit for every row, so queue-vs-sweep
  variance and READY/commit/done order concordance become decidable across
  the whole wave instead of one fill trio. No new tool.
- **DATA:** measured this run at HEAD `515968e` (committer 01:10:19Z on
  2026-12-13). Subject commit
  `49e1b2f2ea373f9aa4dd8e1bdcf9ea72d2566a91` (committer 00:27:37Z), parent
  `b91100e` (git38, measured), child `a7946bc` (git23, whose parent is
  `49e1b2f`, measured), one file `studies/git37-wave231-landing-1212.md`
  +477/-0, blob `37cc52a7d59e8391c4daa12832744265652a4410` identical at the
  commit and at HEAD, empty diff to HEAD (0 bytes), ancestor of HEAD
  (exit 0), exactly one `--all --grep` hit and one path commit for the
  subject row, no `*221942*` ref surviving. All twenty allocated rows'
  commits located by row-id grep this run: span 00:25:43Z-00:27:48Z, subject
  at position 18 of 20, commit gaps 3-19 s (median 6 s). Subject artefact
  CHECK re-run at HEAD: `studies/git37-wave231-landing-1212.md` greps 39 date
  lines and freshens exit 0 with `dated=14 oldest=2026-12-12
  reference=2026-12-13` — both verbatim against its in-blob READY line;
  baseline suite at this HEAD before any edit: `5093 passed, 4 skipped, 312 xfailed`.
  Hub seconds come from this brief only — `notes_of` drops note `at`
  (`burst/supervisor.py:102`) — so every hub second is tier B. Row-id decode
  method: `tests/test_fill23_claim_to_land_1210.py:147-150`.
- **PLAN:** (1) stand-down + brief CHECK red; (2) five-way identity of
  `49e1b2f` plus parent/child position replay and the twenty-row drain
  replay; (3) evidence table grading each chain leg, with NIC stated where
  the brief is silent (claim/pulse, separate SEEN, READY sha); (4) legs on
  labelled inputs (stdlib datetime, this run) and the fill11 cohort table;
  (5) re-run the subject artefact's CHECK numbers and recompute its printed
  weighted scores at this HEAD; (6) findings, scored ranked conclusion with
  a named winner, dated sources, Risks, CHECK + freshness + full suite;
  (7) reader + checker sub-agents for read-back and the run.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave241-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and NIC cells named, LANDED second 00:31:34Z (B) with
  landing sha `49e1b2f…` identified five ways (M); READY->LANDED stated as
  the measured 905 s (B,M,B) decomposed 668 s + 237 s; first-try graded on
  counted evidence; subject artefact CHECK numbers re-run and graded
  numbers-vs-prose including its printed weighted scores; >=5 dated sources
  inside thresholds (freshness exit 0); ranked conclusion winner first;
  every commit this row makes touches this one studies file only and
  `git status --porcelain` then shows nothing but the pre-existing harness
  `opencode.json` edit, never staged; full suite green with its count on
  the RESULT line.

## Question

The subject row is this seat's own fill11 row, filed 2026-12-12T22:19:42Z (D),
SEEN+READY 2026-12-13T00:16:29Z (B), committed 00:27:37Z (M) at position 18
of the twenty-commit wave241 drain, flipped done 00:31:34Z (B). What is its
honest note chain, what is its READY->LANDED, was it first-try, does the
artefact it landed survive the re-run test its own text prescribes — and what
does an eighteen-of-twenty READY position with the wave's third-shortest total
latency say about reading a batched drain?

Answer, up front: the landing is on main, verified five ways (F1); the chain
is complete from SEEN+READY onward but its claim/pulse leg and its separate
SEEN second are NIC for this seat in this brief (F2); **READY->LANDED is a
measured 905 s, decomposing as 668 s READY->commit queue plus a 237 s
commit->note sweep**, so a commit->note-only budget understates this row's
wait 3.8x (F3); **first-try** on counted evidence (F4); across all twenty
rows the READY order, the commit order and the hub-done order are identical
— 20/20 positions, 190/190 concordant pairs per clock pair — and the sweep
term is near-constant (231-254 s) while the queue term carries nearly all
the variance (194-939 s, a 745 s spread against the sweep's 23 s band), so
git37's short total is its late READY position in a
batched drain, not a seat performance (F5); the subject artefact's CHECK
numbers reproduce verbatim at this HEAD (grep, freshness and suite counts
identical) and four of its five printed weighted
scores recompute exactly, but its rule-3 weighted score prints 4.60 against
a recomputed 4.40 and its ranks-2-3 tie claim inherits that error (F6); and
both leader probes follow this flip (+139 s, +300 s), so both are consistent
observation probes for this wave (F7).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `515968e`,
freeze 01:10:19Z on 2026-12-13), **B** (brief-relayed: this row's fill20
brief; the hub board is not in this clone), **D** (derived: row-id
first-12-digits YYMMDDHHMMSS UTC decode per
`tests/test_fill23_claim_to_land_1210.py:147-150`, or stdlib `datetime`
subtraction on labelled inputs, computed this run), **B-text** (quoted by a
file inside this clone) or **NIC** (searched for, not found; never
interpolated). Two clocks are kept apart: `commit_at` (committer UTC, M) and
`note_at` (hub note, B). Landing identity is tested five ways:
`--all --grep` hit count, `git show` stat, parent/child chain,
`merge-base --is-ancestor`, and blob equality commit vs HEAD.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612122219425b626d` (digits `261212221942`) | 2026-12-12T22:19:42Z | D (decode) | Filing clock; also the wave231 study's own row (B-text, subject artefact :6-8) | Claim time or claimant |
| 2 | Claim / BURST-404 / BRIEF-MIRROR / pulse flip to todo | **not stated for this seat in this brief** (the brief names the BURST 404-mirror rows of other seats and git23's RED-push/pulse chain, no pulse second for git37) | NIC | Only that the row was todo by row 3 | Any split of the 7007 s filed->READY leg into queue vs work |
| 3 | SEEN note (`SEEN: pytest on the branch: …`, produced at `burst/supervisor.py:537`) | not separated from READY; brief states one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 00:16:29Z | The SEEN's own second |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present, 5-part (`studies/git37-wave231-landing-1212.md:74-138`) | B-text (in blob) | The landed attempt carried the FIRST-GO note | That the kit's named door test ran — `tools/test_study_door.py` absent (this run) |
| 5 | READY note (at/by/sha) | **at 2026-12-13T00:16:29Z** (B); by the git37 seat; branch `burst/t_2612122219425b626d`; READY-named sha **not carried in the artefact by design** (subject artefact :462-465) | B (at) / NIC (sha) | The row self-flagged READY 668 s before its landed commit | The pre-squash branch tip it named |
| 6 | FIX round(s) after READY | none named in this brief for git37 (the brief's FIX round-1 is git23's); exactly one `--all --grep` hit and one path commit in the clone (M) | B negative / M negative | No hold condition fired at the 01:10:19Z freeze | A hub-side FIX stream — unpublished in this clone; see F4 |
| 7 | Landed commit naming seat git37 + row id | **`49e1b2f2ea373f9aa4dd8e1bdcf9ea72d2566a91`**, committer 2026-12-13T00:27:37Z, parent `b91100e…` (git38), child `a7946bc…` (git23, parent = this sha), drain position 18 of 20, one file +477/-0 | M | This drain's landing commit for this row exists in the clone; position pinned by the parent/child chain and the twenty-row replay, not by clock proximity | Any note-leg second |
| 8 | Squash equivalence | blob `37cc52a7d59e8391c4daa12832744265652a4410` identical at `49e1b2f:` and at `HEAD:`; diff to HEAD 0 bytes; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed | That no later row re-touched the file (one path commit, row 6) |
| 9 | Pre-land seat branch | no `*221942*` ref survives (`for-each-ref`, this run) | M (absence) | The seat branch was pruned after the squash | The pre-squash tip — NIC, and by the artefact's own handoff design unrecoverable from the blob |
| 10 | Hub LANDED flip | 2026-12-13T00:31:34Z | B (brief) | Position on the hub clock; commit->note 237 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha/at | hub-side note not in clone; the commit it recorded is `49e1b2f…` | NIC (note) / M (commit) | The sha a LANDED note for this row must have recorded is pinned five ways | The note's own text |
| 12 | Landing-time suite for the subject | in-blob `5093 passed, 4 skipped, 312 xfailed` (subject artefact :471-474, its HEAD `ba8c4b8`); baseline re-run at HEAD `515968e` this run: `5093 passed, 4 skipped, 312 xfailed` (S9) | B-text / M (re-run) | The row landed green at its freeze, and identical counts reproduce at this HEAD — stability across every landing between the two HEADs (F6) | A count at any other commit |
| 13 | Leader OPEN=0 probes | 00:33:53Z (139 s **after** this flip) and 00:36:34Z (300 s after) | B | The seat was zeroed by this wave; both probes can observe this row's flip (F7) | The probes' scope beyond the twenty listed seats |
| 14 | Audit freeze for this study | HEAD `515968e` committer 2026-12-13T01:10:19Z; audit run 2026-12-13T01:18Z | M | The state every M cell above was read at | Any hub-side state after 00:31:39Z (last stated flip) |

Read strictly: rows 7-8 are the strongest facts (M). Row 2 is the weakest
cell in this seat's chain — not because the leg is long, but because this
brief states pulse seconds for git23's chain and none for git37, so the
7007 s filed->READY leg cannot be split for this row (F2, rule 1 below).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 3/5) | 7007 s (1h56m47s) | D -> hub note (B) | D; claim + pulse + work inseparable (row 2 NIC) — 88.6% of filed->LANDED |
| SEEN+READY -> landed commit (5 -> 7) | **668 s (11m08s)** | hub note (B) -> committer (M) | D; lander queue until the batched drain |
| landed commit -> LANDED note (7 -> 10) | **237 s (3m57s)** | committer (M) -> hub note (B) | D; the sweep leg at drain position 18 of 20 |
| **READY -> LANDED (total, 5 -> 10)** | **905 s (15m05s)** | hub note (B) -> hub note (B) | **measured** — both seconds stated in the brief, commit between them (M) |
| filed -> landed commit (1 -> 7) | 7675 s (2h07m55s) | D -> committer (M) | D |
| filed -> LANDED note (1 -> 10) | 7912 s (2h11m52s) | D -> hub note (B) | D; a total, not a work time |
| LANDED note -> probe 00:33:53Z (10 -> 13) | 139 s | hub note (B) -> hub probe (B) | D; exact, probe second stated |
| LANDED note -> probe 00:36:34Z | 300 s | hub note (B) -> hub probe (B) | D; exact |
| LANDED note -> this row filed (10 -> refill) | 492 s | hub note (B) -> D | D; seat-zero -> refill reaction for the wave241 cycle |
| landed commit -> clone HEAD committer (01:10:19Z) | 2562 s (42m42s) | committer (M) -> committer (M) | M-derived; a mirror-lag ceiling only |

## The wave241 drain — three clocks, one order (M commits; hub seconds B)

The twenty allocated rows READY'd between 00:10:04Z (git49) and 00:24:34Z
(git41), committed in one batch 00:25:43Z-00:27:48Z (125 s, gaps 3-19 s,
median 6 s), and flipped done 00:29:57Z-00:31:39Z (102 s). Computed this run
on the brief seconds and the measured commits:

1. **READY order = commit order = hub-done order, 20/20.** Every clock pair
   is concordant on all 190 pairs (0 inversions). git37 sits 18th on every
   clock: by READY (00:16:29Z; only git23's 00:16:36Z and git41's 00:24:34Z
   are later), by commit (00:27:37Z), and by done (00:31:34Z; only git23's
   00:31:36Z and git41's 00:31:39Z are later) — the coincidence of orders a
   FIFO lander would produce.
2. **The sweep is near-constant; the queue absorbs the READY spread.**
   commit->note runs 231-254 s across the twenty rows (git37: 237 s) while
   READY->commit runs 194-939 s, trending down the drain (939 s at its head,
   666 s at position 19, small rises where a commit gap beats a READY gap)
   as the fixed commit batch catches up with late READYs. Total READY->LANDED
   therefore spans 425-1193 s (median 1053 s, this run), and a row's total
   is mostly a function of when in the batch window it READY'd.
3. **git37's 905 s is the wave's third-shortest total** (after git41's
   425 s — the last READY, 194 s before its commit, compressed against the
   drain end — and git23's 900 s from its post-FIX re-READY at 00:16:36Z,
   7 s after git37's own READY). 148 s below the 1053 s median, git37's
   queue term (668 s) is likewise third-shortest. Nothing seat-specific is
   needed to explain either number: position 18 of 20 in READY order inside
   a batch that commits everyone within 125 s produces this ordering.

Per-row queue/sweep/total (s, computed this run; READY and done tier B,
commit tier M):

| Seat | READY | Commit | Done | Queue | Sweep | Total |
|---|---|---|---|---|---|---|
| git49 | 00:10:04Z | 00:25:43Z | 00:29:57Z | 939 | 254 | 1193 |
| git17 | 00:11:35Z | 00:25:50Z | 00:30:01Z | 855 | 251 | 1106 |
| git33 | 00:11:51Z | 00:26:09Z | 00:30:06Z | 858 | 237 | 1095 |
| git9 | 00:12:09Z | 00:26:16Z | 00:30:11Z | 847 | 235 | 1082 |
| git10 | 00:12:16Z | 00:26:25Z | 00:30:19Z | 849 | 234 | 1083 |
| git39 | 00:12:39Z | 00:26:31Z | 00:30:23Z | 832 | 232 | 1064 |
| git36 | 00:12:54Z | 00:26:34Z | 00:30:28Z | 820 | 234 | 1054 |
| git8 | 00:12:59Z | 00:26:39Z | 00:30:35Z | 820 | 236 | 1056 |
| git40 | 00:13:03Z | 00:26:42Z | 00:30:41Z | 819 | 239 | 1058 |
| git5 | 00:13:14Z | 00:26:48Z | 00:30:47Z | 814 | 239 | 1053 |
| git35 | 00:13:16Z | 00:26:56Z | 00:30:49Z | 820 | 233 | 1053 |
| git7 | 00:13:21Z | 00:27:02Z | 00:30:54Z | 821 | 232 | 1053 |
| git32 | 00:13:41Z | 00:27:09Z | 00:31:05Z | 808 | 236 | 1044 |
| git6 | 00:14:14Z | 00:27:16Z | 00:31:10Z | 782 | 234 | 1016 |
| git34 | 00:14:46Z | 00:27:23Z | 00:31:16Z | 757 | 233 | 990 |
| git31 | 00:15:07Z | 00:27:27Z | 00:31:23Z | 740 | 236 | 976 |
| git38 | 00:15:31Z | 00:27:32Z | 00:31:28Z | 721 | 236 | 957 |
| **git37** | **00:16:29Z** | **00:27:37Z** | **00:31:34Z** | **668** | **237** | **905** |
| git23 | 00:16:36Z | 00:27:42Z | 00:31:36Z | 666 | 234 | 900 |
| git41 | 00:24:34Z | 00:27:48Z | 00:31:39Z | 194 | 231 | 425 |

The subject's fill (fill11: git36, git40, git32, git31, git37) preserves the
same triple order inside the wave, with totals 1054/1058/1044/976/905 s — a
153 s within-fill span against the wave's 768 s span, accounted for by
READY position (00:12:54Z-00:16:29Z) against the fixed batch to within the
23 s sweep band.

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_2612122219425b626d` returns exactly one commit (this
run, HEAD `515968e`); `git show` gives one file,
`studies/git37-wave231-landing-1212.md` +477/-0, parent `b91100e`;
`git show` on the child `a7946bc` names `49e1b2f…` as its parent, and the
twenty-row replay pins drain position 18 of 20 from the object graph;
`merge-base --is-ancestor 49e1b2f HEAD` exits 0; blob `37cc52a7…` is
identical at the landed sha and at HEAD with an empty diff. PASS-ID, not
PARTIAL-NOTE. Mirror-lag ceiling: the commit was in this clone by the HEAD
committer freeze 01:10:19Z, bounding lag at <= 2562 s — stated as a ceiling,
not a point.

F2. **The chain is complete from SEEN+READY onward; exactly two time legs
stay NIC, and both are this seat's cells.** (a) The claim/pulse second: this brief
states git23's RED-push -> pulse -> FIX -> re-READY chain in full and no
claim or pulse second for git37, so the 7007 s filed->READY leg is an
undifferentiated queue-plus-work total. (b) The separate SEEN second: the
brief states one combined `SEEN+READY` second for every seat, so the SEEN
the supervisor posts at `burst/supervisor.py:537` immediately before its
READY at :538 has no own second anywhere. Every other time leg is stamped:
filed (D), SEEN+READY (B), commit (M), LANDED (B). The READY-named sha
additionally stays NIC by the artefact's own handoff design (row 5).

F3. **READY->LANDED is a measured 905 s; the queue is 73.8% of it.** 668 s
READY->commit + 237 s commit->LANDED note = 905 s, no interior NIC leg.
Across the twenty stated pairs (this run): queue term [194 s, 939 s], sweep
[231 s, 254 s] — a 23 s band against the queue's 745 s spread — total
[425 s, 1193 s], median 1053 s. A budget built on commit->note alone
understates this row's wait 3.8x (905/237 = 3.82) and the wave's first row's
wait 4.7x (1193/254). The sweep is the batch's near-fixed cadence
(231-254 s); the queue is where READY position mainly lives.

F4. **First-try, evidenced on counted negatives.** One mainline commit names
the row id (M); one commit touches the artefact path (M); no surviving
`burst/t_2612122219425b626d` ref and no salvage commit (M absence); the brief
names no FIX round for git37 — its one FIX chain is git23's, complete with
re-READY at 00:16:36Z (B negative for this seat); the artefact carries one
STUDY note and no FIX round of its own (B-text); its in-blob suite line
records green at landing (row 12). Stated limit, as the subject artefact
stated its own: the hub FIX-note stream is unpublished in this clone, so "no
FIX was ever posted" is stronger than this file claims — what is counted is
that no FIX left a second commit, a salvage, or a named hold for this seat.

F5. **In a batched drain, total latency tracks READY position, not seats.**
The table above: READY order, commit order and hub-done order identical on
all twenty rows (190/190 concordant pairs per clock pair, 0 inversions);
sweep confined to a 23 s band while queue trends from 939 s at the head of
the READY order to 666 s at position 19 and collapses to 194 s for the last
READY (git41, 00:24:34Z)
against the fixed batch end. git37 — 18th to READY, 3rd-shortest total —
differs from git23 (900 s) by a 5 s total gap on a 7 s READY gap
(00:16:29Z vs 00:16:36Z; queue +2 s, sweep +3 s). The honest unit of comparison is the drain position (or the
fill, whose five totals span 153 s inside the wave's 768 s), never the seat,
on a single wave.

F6. **The subject artefact's CHECK numbers reproduce verbatim; one printed
weighted score in its ranked table does not.** Re-run at HEAD `515968e` this
run: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git37-wave231-landing-1212.md` = 39 date lines — exactly the value
its READY section recorded (:467-469). The freshness tool on it exits 0 and
prints the identical summary it quoted (`dated=14 oldest=2026-12-12
reference=2026-12-13`). Recomputing its five printed weighted scores from
its printed inputs at weights 0.40/0.30/0.30 (:364-376), this run: rules 1,
2, 4, 5 recompute exactly (4.70 / 4.60 / 4.30 / 4.00); rule 3 prints inputs
5/4/4 with weighted **4.60** against a recomputed **4.40** (+0.20). Its
text claim of a tie at ranks 2-3 (:367-368) rests on that printed 4.60;
corrected, rule 2 (4.60) leads rule 3 (4.40) outright. The ranking order and
the winner are unchanged — the defect is arithmetic, not ordinal — and the
baseline suite at this HEAD returns `5093 passed, 4 skipped, 312 xfailed`,
identical counts to its in-blob line at its own HEAD (row 12). Grade: CHECK
output 2 of 2 reproduced verbatim and suite counts identical; printed
scores 4 of 5 exact, 1 misprinted by +0.20 with its tie claim inheriting
the error.

F7. **Both probes follow this flip.** 00:33:53Z is 139 s after the
00:31:34Z flip and 00:36:34Z is 300 s after it, so unlike the wave231
subject — whose first probe preceded its flip by 48 s — either probe can be
this wave's observation probe, and the two probes' identical OPEN=0 result
is a consistent double observation, not a race against the sweep.

F8. **Other open rows at freeze, cited honestly.** The todo-READY rows
pending the lander (git15, git42), the BURST rows still claimed on
404-mirror briefs, scoped landed >=1046 (cycle241), and the restore target
open >=50 / every-seat >=1 are brief tier B at the 00:36:34Z probe and are
not re-measured here. This row's own brief is readable, so no BRIEF-MIRROR
wait applies to this seat.

## Ranked conclusion (first = do first)

Weights inherited unchanged from this seat's wave231 audit so scores stay
comparable across the seat's line (`studies/git37-wave231-landing-1212.md:364-368`):
comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt today),
measurability 0.30. Scores 1-5, justified by F1-F8 — with every weighted
cell recomputed from its printed inputs this run (the F6 lesson applied to
this table itself).

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Export per-row clock seconds at landing — claim/pulse, SEEN and READY as separate fields, not one combined second** — in the landing pass snapshot loop (`superleader/landing_process.py` `process_queue` :973; `RowResult` :347 carries row/branch/sha but no timestamp, re-read this run) with a test asserting the fields emit per row (red first, then green). Wave241 proves the payoff at n=20: with READY, commit and LANDED seconds all stated, F3/F5 are arithmetic across the whole drain, and the two time cells still NIC for this seat (F2) are exactly a missing pulse second and the combined SEEN+READY second. The standing rule of this seat's line, carried from wave218 through wave231 into this cut | 5 | 4 | 5 | **4.70** |
| 2 | **Re-run a landed artefact's named CHECK commands at the audit HEAD and recompute its printed scores, grading numbers separately from prose** — re-applied here: grep 39 and the identical freshness summary reproduce verbatim at HEAD `515968e` (F6), and recomputing the subject's five weighted cells catches the one misprint (+0.20, with its tie claim inheriting the error) that a prose read passes. Cheap, no code change, and the only test that separates a measured artefact from a placeholder one | 4 | 5 | 5 | **4.60** |
| 3 | **Budget READY->LANDED as queue + sweep and publish both spans beside any offset** — measured here 668 s + 237 s = 905 s (F3); drain-wide the sweep holds a 23 s band [231 s, 254 s] while the queue spreads [194 s, 939 s] with READY position. A commit->note-only SLA understates this row 3.8x and the wave's first row 4.7x. Depends on rule 1's export for per-row queue terms beyond brief-carried seconds, hence ranked below it | 5 | 4 | 4 | **4.40** |
| 4 | **Compare rows by drain position (or fill), never seat-by-seat on one wave** — READY/commit/done orders identical 20/20 (F5); git37's 905 s vs git23's 900 s rides on a 7 s READY gap (queue +2 s, sweep +3 s, netting +5 s), and the fill11 five span 153 s inside the wave's 768 s. Publish READY position beside any per-seat latency | 4 | 5 | 4 | **4.30** |
| 5 | **Verify the landed sha five ways before writing any chain cell** — grep count, stat, parent/child, ancestor, blob equality (F1). The READY-named pre-squash sha stays NIC by this seat's own artefact design (row 5), so identity rests on the object graph | 4 | 5 | 3 | **4.00** |

**Winner: rule 1, executed first.** Rules 2-5 are all executable today on
brief-carried seconds and are ordered behind it only because rule 1 is what
makes them readouts instead of replays on the next drain whose brief omits a
second — as this brief omitted git37's pulse second. First executable step
(no code in this study row, which may touch only its one studies file):
extend `RowResult` emission in `process_queue` with `claim_at`, `seen_at`,
`ready_at`, `landed_sha`, `landed_at` per row; its test feeds a two-row queue
with a combined SEEN+READY note and asserts the emitted record separates the
seconds or fails red naming the combined field. Check:
`python3 -m pytest -q` (full suite) plus the new test file's own run.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill20 brief (git37 allocation: subject row done 2026-12-13T00:31:34Z; SEEN+READY 00:16:29Z; all twenty allocations with READY/done seconds; probes 00:33:53Z and 00:36:34Z OPEN=0; git23 full FIX chain; git15/git42 pending; scoped landed >=1046 cycle241) | 2026-12-13 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `515968e` (committer 2026-12-13T01:10:19Z): five-way identity of `49e1b2f`, parent `b91100e`, child `a7946bc` naming `49e1b2f` as parent, blob equality, empty diff, ancestor check, one-hit grep counts, no surviving `*221942*` ref, stand-down probes, UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed artefact `studies/git37-wave231-landing-1212.md` (commit `49e1b2f`, committer 2026-12-13T00:27:37Z, +477/-0): STUDY note lines 74-138, evidence lines 182-197, legs lines 206-217, ranked table lines 370-376, READY lines 460-477 carrying no self-sha by design; its CHECK numbers and printed scores re-graded in F6 | 2026-12-13 | tool (within 60d) |
| S4 | Subject's predecessor artefact `studies/git37-wave218-landing-1212.md` read at HEAD this run: the seat-line method (five-way identity, two clocks, re-run-the-CHECK grading) this cut extends | 2026-12-12 | tool (within 60d) |
| S5 | Wave241 drain replay this run: all twenty allocated rows' commits located by row-id grep at HEAD `515968e`, committer span 00:25:43Z-00:27:48Z on 2026-12-13, subject at position 18 of 20, gaps 3-19 s; per-row queue/sweep/total computed from S1 seconds against these commits | 2026-12-13 | measured (within 60d) |
| S6 | `burst/supervisor.py` lines 102, 537-538 (read at HEAD this run): `notes_of` drops note `at`; the SEEN note text (`SEEN: pytest on the branch: …`) posted immediately before the READY note form, only when `trc == 0` | 2026-12-13 | tool (within 60d) |
| S7 | `superleader/landing_process.py` lines 347, 973 (read at HEAD this run): the landing pass whose `RowResult` carries no timestamp, which rule 1 extends | 2026-12-13 | tool (within 60d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py` lines 147-150 (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method used for every D filing clock in this file | 2026-12-12 | method (within 2y) |
| S9 | Baseline full-suite run at HEAD `515968e` before any edit this row made: `5093 passed, 4 skipped, 312 xfailed` (exit 0) — graded against the subject artefact's in-blob landing-time line in F6 | 2026-12-13 | measured (within 60d) |
| S10 | `tools/study_freshness_check.py` header lines 2-8 (read at HEAD this run): the dated-source definition and 60-day / 2-year freshness thresholds used for the age classes above, plus `burst/KIT_PREAMBLE.txt:17` recording the absent study-door test | 2026-12-13 | tool (within 60d) |

Ten dated sources; tool sources S3, S4, S6, S7 and S10 are within 60 days of
the 2026-12-13 reference, measured sources S2, S5 and S9 are this run,
brief-stated S1 is this cycle, method source S8 within 2 years. No Sources
line above carries a date different from its column date (embedded full
dates in S1/S2/S3/S5 repeat their column date): measurement strings from
re-runs live in F6 and CHECK, per the subject artefact's own rank-2 rule. Hub seconds are
brief tier B (S1); nothing hub-side was re-measured in this clone and no
number above rests on an invented timestamp.

## Risks

- Every hub second is brief tier B; the 905 s is arithmetic on two stated
  seconds (00:16:29Z, 00:31:34Z) with the measured commit between them, not
  a hub replay. If a hub export disagrees with either, F3 and rules 1/3
  must be re-issued, not patched.
- Row 2 (claim/pulse) is NIC for this seat: the 7007 s filed->READY leg mixes
  queue wait, claim reaction and build with no carrier to split it, and the
  88.6% share in the legs table inherits that limit.
- The SEEN second is combined with READY (row 3): supervisor code order
  (`burst/supervisor.py:537-538`) posts SEEN immediately before READY, so the
  combined second bounds the SEEN-to-READY gap at >= 0 s and nothing tighter
  is claimed.
- First-try (F4) rests on counted negatives in-clone plus a brief negative;
  the hub FIX-note stream is unpublished here, so a FIX that left no commit
  would be invisible to this audit — stated, not smoothed.
- The triple-order reading (F5) is n=20 inside one drain; the 190/190
  concordance is measured on this wave's stated seconds, but generalising
  "sweep stays near-constant" beyond a 23 s band observed once needs the next
  drain's rows, which rule 1's export would make a readout.
- The probe legs (F7) assume the brief's probe seconds are exact as stated;
  if either probe second is itself minute-rounded on the hub, the +139 s /
  +300 s legs degrade to bounds — the ordering (both probes after this flip)
  survives any rounding under 139 s, and does not survive a larger one.
- Other-open-row states (git15/git42 pending, BURST 404-mirror claims,
  scoped landed >=1046, open >=50 target) are brief tier B at the 00:36:34Z
  probe.

## FILES

studies/git37-wave241-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave241-landing-1212.md`
  — red first (exit 2, no file, this run); green count carried on the READY
  note below (floor >= 5); re-measured after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave241-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Subject-artefact re-runs (detail in F6): brief CHECK and freshness on
  `studies/git37-wave231-landing-1212.md` at HEAD `515968e`, values in F6 —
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

READY: branch `burst/t_2612130039468170bd`; evidence commit: the first commit
that adds this file — its sha is recorded on the row note at READY time, never
inside this file (this seat's standing form, subject artefact :462-465). One
new file: `studies/git37-wave241-landing-1212.md`.

CHECK output (measured 2026-12-13, re-run after this restatement): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave241-landing-1212.md`
= 39 (exit 0, floor >= 5, re-measured after this restatement);
freshness
`python3 tools/study_freshness_check.py studies/git37-wave241-landing-1212.md`
= exit 0, `dated=15 oldest=2026-12-12 reference=2026-12-13`; full suite `python3 -m pytest -q` counts:
`5093 passed, 4 skipped, 312 xfailed` (exit 0; checker sub-agent run and author baseline at
HEAD `515968e` compared in the row note). `git status --porcelain` then shows
only this studies file added by this row plus the pre-existing unstaged
harness `opencode.json` edit, never staged; every commit this row made touches
this one studies file only.
