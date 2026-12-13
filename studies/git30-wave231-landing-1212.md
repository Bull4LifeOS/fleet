# git30 wave231 landing 2026-12-12: git30's fill7 row t_261212184922dddc35 lands 5th on both clocks and its READY->LANDED is finally measured at 754 s (521 s queue + 233 s sweep) — inside, and collapsing, the [154 s, 4119 s] bound its own wave212 cut had to publish, while 11581 s of filing wait before READY is 93.9% of its filed->LANDED total

Slug: `git30-wave231-landing-1212` · Study date: 2026-12-13 · Seat: git30 ·
Subject row: `t_261212184922dddc35` (SL-GOAL fill7, cycle212 replacements —
this seat's own just-landed row, hub done 2026-12-12T22:14:57Z, **5th flip**
of the wave231 drain) · This row: `t_2612122219358f9217` (SL-GOAL fill11,
cycle231 replacements, filed 2026-12-12T22:19:35Z decoded).

FILES: studies/git30-wave231-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git30-wave231-landing-1212.md` was absent in this worktree
  (`ls` exit 2) and `git log --all --oneline --
  studies/git30-wave231-landing-1212.md` returned 0 lines, so no sibling row
  landed this file first. Nine sibling wave231 studies are already in the
  clone at HEAD (`git3`, `git13`, `git14`, `git19`, `git31`, `git32`, `git36`,
  `git37`, `git40` — `ls studies | grep -c wave231` = 9, this run); each seat
  keeps its own slug, so no collision and this seat does not stand down.
- The subject row's landing is clean: exactly one mainline commit for its
  row id (`--all --grep` = 1, this run), one file, and this brief names no
  FIX round for this seat. The subject's own landed artefact
  `studies/git30-wave212-landing-1212.md` is readable in the clone and
  carries its row note with branch `burst/t_261212184922dddc35` (in-blob),
  so no brief-not-readable / BRIEF-MIRROR wait applies to this seat; the
  brief's BURST 404-mirror claimed-stuck rows (fill10/fill3d/fill13 briefs)
  and the git26 fill7 BURST rc0 stall-cut at 22:06:50Z are other rows,
  cited and not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration (provider/model written by this seat's environment
  before this row's first edit), never staged by this row — the same edit
  recorded in-tree by this seat's prior cuts
  (`studies/git30-wave212-landing-1212.md:24-27`).

Brief CHECK red first (2026-12-13, before this write): `grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave231-landing-1212.md` exits 2
(no such file). The measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Wave231 drain, git clock (tier M, this run): commits 22:10:42Z-22:12:17Z
  (95 s commit span), twelve commits, contiguous in first-parent order
  (`3a08b5a..3d33a76`, each commit's parent the previous row's commit; the
  subject's parent is `6e65602`, the drain's position-4 commit).
- Wave231 drain, hub clock (tier B, this brief): hub done 22:14:44Z-22:15:21Z
  (37 s hub span), eleven seats, git14 first at 22:14:44Z and git32 last at
  22:15:21Z; the subject is the 5th flip at 22:14:57Z.
- Leader recount after the wave (tier B): probes 22:14:18Z and 22:16:43Z,
  OPEN=0 on each of the eleven seats. Both seconds are stated as seconds in
  this brief, so the note->probe legs below are arithmetic, not minute-class
  bounds.
- Clone HEAD freeze: `515968e353b54325358e1757e39c21c7df61283f`, committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z (git, tier M); every M
  cell below was read at that HEAD. Audit freeze 2026-12-13T01:19:01Z
  (`date -u`, this run, at this file's first write).
- My own row filed 2026-12-12T22:19:35Z (row-id decode, tier D) — 4 m 14 s
  after the last hub flip of the drain it audits (22:15:21Z) and 2 m 52 s
  after the 22:16:43Z probe, which is why this study exists.
- Everything below is true only at its stated freeze. The brief's other
  open-row context (BURST rows still claimed on 404-mirror with
  fill10/fill3d/fill13 briefs; git26's fill7 row on a BURST rc0 stall-cut at
  22:06:50Z staying open for the lead; scoped landed >=997, cycle231; the
  fill's stated restore target open >=50 and every-seat >=1) is brief tier B
  at the 22:16:43Z probe, quoted and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`, this checkout) names
`tools/test_study_door.py` as this note's check; that path does not exist
here (`ls tools/` returns only `study_freshness_check.py`, this run), so
per in-tree precedent (`studies/git30-wave212-landing-1212.md:59-65`,
`studies/git14-wave231-landing-1212.md:67-73`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill11 git30 allocation: audit this seat's own just-landed row
  `t_261212184922dddc35` (hub done 2026-12-12T22:14:57Z, SEEN+READY
  22:02:23Z) from hub row/note evidence to dated sources plus one ranked
  conclusion: its note chain (claim/BURST-404 -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs
  FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do
  first). One new file, this slug; nothing else changes. Stand down if the
  same file landed first from another row.
- **BEST:** Extend, do not rebuild. The subject's own landed artefact
  `studies/git30-wave212-landing-1212.md` (commit `f7e9a0f`, this drain)
  already fixed this seat's tier labels, evidence-table, two-clocks,
  band-identity and bound forms — and closed its subject chain as the bound
  [154 s, 4119 s] precisely because the READY second was NIC in the clone
  (`studies/git30-wave212-landing-1212.md:307-318`). The gap this cut fills
  is that this brief states hub-side note **seconds** for the fill11 rows
  (SEEN+READY, LANDED, both probes), so this seat's READY->LANDED stops
  being a bound for the first time: the subject's own 754 s lands inside
  its published bound, and the drain-ordering question the wave212 cut
  could only pose (no READY seconds at all) is decidable against READY
  order with 55 pairs of stated seconds. No new tool; the cohort table
  below is this seat's existing house form, one row wider.
- **DATA:** Measured this run at HEAD `515968e` (committer
  2026-12-13T01:10:19Z). Subject commit
  `f7e9a0f6108f480dc430cd65c1f30c3b7d5d3905` (committer
  2026-12-12T22:11:04Z), parent `6e65602`, one file
  `studies/git30-wave212-landing-1212.md` +520/-0, blob
  `66a3b1f8f834d3146d8adb5a5519b5d1295c48d0` identical at the sha and at
  HEAD, ancestor of HEAD (exit 0), exactly one `--all --grep` hit for the
  subject row id. Eleven sibling commits of the same drain, all one-hit
  (`3a08b5a`, `629e4e1`, `0340e38`, `6e65602`, `a117055`, `190c64a`,
  `60b43ae`, `bbda4ad`, `5ce9b4c`, `91db2a8`, `3d33a76`). Row-id decodes:
  first 12 digits as YYMMDDHHMMSS UTC (method
  `tests/test_fill23_claim_to_land_1210.py`, decode validated 2026-12-10).
  Hub seconds come from this brief only — the board is hub-side, the one
  local board path is gitignored (`.gitignore:7-8`), and in-tree `notes_of`
  drops note `at` (`burst/supervisor.py:102-106`) — so every hub second is
  tier B, never re-measured here. Four landed wave231 siblings corroborate
  the subject's cells in-tree (`studies/git14-wave231-landing-1212.md:231`,
  `studies/git13-wave231-landing-1212.md:212`,
  `studies/git19-wave231-landing-1212.md:221`,
  `studies/git36-wave231-landing-1212.md:245`).
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the
  subject's identity five ways — done in DATA; (3) build the twelve-row
  cohort table (git order, hub seconds, filed decodes) from one measured
  script; (4) grade the subject's chain per leg with a tier per cell;
  (5) compute the legs and cohort statistics (READY-order concordance,
  filing-age concordance, spans, READY->LANDED distribution) with stdlib
  `datetime` on labelled inputs; (6) findings F1-F8, ranked conclusion,
  sources, then CHECK + freshness + full suite; (7) reader + checker
  sub-agents for the read-back and the run, per this row's working rules.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave231-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell, LANDED second 22:14:57Z (B) with the landing sha
  identified five ways (M); READY->LANDED stated as the measured 754 s (B,B)
  with its 521 s READY->commit term, inside the wave212 bound
  [154 s, 4119 s]; cohort table 12 rows with git order, hub order, both
  spans and the band; >=5 dated sources inside thresholds (freshness exit
  0); ranked conclusion winner first; every commit this row made touches
  this one studies file only, and `git status --porcelain` then shows
  nothing but the pre-existing unstaged harness `opencode.json` edit; full
  suite green with its count on the READY note.

## Question

The subject row is this seat's own fill7 row, SEEN+READY at
2026-12-12T22:02:23Z (brief) and flipped done at 2026-12-12T22:14:57Z
(brief) as the 5th flip of a twelve-commit drain whose git clock ran
22:10:42Z-22:12:17Z and whose hub clock ran 22:14:44Z-22:15:21Z. What is
its true note chain, what is its honest READY->LANDED, was it first-try,
and what does closing this seat's own prior bound say about ordering a
landing pass and about quoting a row's wait?

Answer, up front: the landing is on main and verified five ways (F1); the
chain is complete on the hub seconds the brief states — filed 18:49:22Z,
SEEN+READY 22:02:23Z, commit 22:11:04Z, LANDED 22:14:57Z — with only the
claim/pulse split and the SEEN's own second inside the combined note
unpinned (F2); **READY->LANDED is a measured 754 s (12m34s), not the bound
[154 s, 4119 s] the wave212 cut published**, and 521 s of it is
READY->commit queue wait against a 233 s sweep, so quoting commit->note
as the latency understates this row's wait 3.2x (F3); the row is
**first-try** on the git clock — one mainline commit, one file, no FIX leg
named for this seat (F4); **the pass is READY-FIFO, 55/55 concordant and
0 inversions against commit order, while filing age anti-orders it 43/66**
— the subject filed 3rd-oldest of twelve and landed 5th, because its
position was set by its READY second, not its filing (F5); and the
subject's filed->LANDED total of 12335 s *looks* like the drain's
second-longest wait but 11581 s of it (93.9%) accrued before READY, so any
wait ranking that pools filed->LANDED punishes queue entry, not landing
(F6). The load-bearing rule stays this seat's standing rule — export the
READY second (and the LANDED second) per row at landing — but this brief
proves the payoff: with hub seconds in the brief, the bound this seat
published one cut ago collapses to arithmetic (F7).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured: commit objects read this run at
HEAD `515968e`, clone freeze 2026-12-13T01:10:19Z), **B** (brief-relayed:
this row's fill11 brief; the hub board is not in this clone), **D**
(derived: row-id first 12 digits as YYMMDDHHMMSS UTC, method
`tests/test_fill23_claim_to_land_1210.py`, or stdlib `datetime` subtraction
on labelled inputs), **B-text** (quoted by a file inside this clone) or
**NIC** (searched for, not found; never interpolated). Two clocks are kept
apart throughout: `commit_at` (committer UTC, M) and `note_at` (hub note,
B). Landing equivalence is tested five ways: `--all --grep` hit count,
`git show` stat, `merge-base --is-ancestor`, blob hash at the sha vs at
HEAD, and parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212184922dddc35` (id digits `261212184922`) | 2026-12-12T18:49:22Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py`) | Filing clock of the subject row; 3rd-oldest filing of the twelve | Claim time or claimant |
| 2 | Claim / pulse flip to todo | second not stated in this brief for this seat | NIC (brief) / B absence | Nothing alone — the filed->READY leg below cannot be split into claim wait vs seat work | Whether the row sat in todo, was claimed, or waited on a mirror before SEEN |
| 3 | SEEN note | not separated from READY in this brief; the brief states one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 22:02:23Z | The SEEN's own second, or the pytest line it carried |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git30-wave212-landing-1212.md:57-128`) | B-text (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the kit's named door test ran — `tools/test_study_door.py` is absent in this checkout |
| 5 | READY note (at/by/sha) | **at 2026-12-12T22:02:23Z** (B); by the git30 seat; branch `burst/t_261212184922dddc35`, evidence sha deferred in-blob to the row note (`studies/git30-wave212-landing-1212.md:509-512`) | B (at) / B-text (document); no numeric READY sha in the landed blob (no 40-hex of its own row, this run) | The row self-flagged READY with a named branch, 8m41s before its landed commit | The live branch head it named, or byte-equality against the dead branch |
| 6 | FIX round(s) after READY (K05) | none named in this brief for this row; no second commit for the row id in the clone | B negative / M negative | No hold condition fired for this row at the audit freeze | A first-try PASS by itself — see F4 for the full evidence set |
| 7 | Landed commit naming seat git30 + row id | **`f7e9a0f6108f480dc430cd65c1f30c3b7d5d3905`**, exactly one `--all --grep` hit, committer 2026-12-12T22:11:04Z, parent `6e65602` (drain position 4), drain position 5 of 12, one file `studies/git30-wave212-landing-1212.md` +520/-0 | M | This drain's landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `66a3b1f8f834d3146d8adb5a5519b5d1295c48d0` identical at `f7e9a0f:studies/git30-wave212-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — PASS-ID, not PARTIAL-NOTE | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | Pre-land seat branch | branch `burst/t_261212184922dddc35` gone (no local or remote-tracking ref matches `*184922*`, this run) | M (absence) | The seat branch was pruned after the squash | The pre-squash tip commit — NIC |
| 10 | Hub LANDED flip | 2026-12-12T22:14:57Z — **5th flip** of the drain (git14 first 22:14:44Z, git32 last 22:15:21Z) | B (brief) | Position on the hub clock; commit->note 233 s (D, F3) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `f7e9a0f` | NIC (note) / M (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed in 73.59s` (exit 0), recorded in the landed file's own CHECK/READY sections | B-text (in blob) | The row landed green; pre-land FIX-rounds would have shown as second commits or a hold — none exist | A count at an arbitrary later commit (later HEADs are re-measured on this row's READY note) |
| 13 | Leader OPEN=0 probes | 22:14:18Z and 22:16:43Z (both stated as seconds) | B | The seat was zeroed by this wave, hence this fill11 study exists; the 22:14:18Z probe precedes the subject flip by 39 s and cannot be this wave's observation probe (F7) | The probes' scope, or any claim/READY second beyond row 5 |
| 14 | Audit freeze for this study | HEAD `515968e` committer 2026-12-13T01:10:19Z; audit freeze 2026-12-13T01:19:01Z | M | The state every M cell above was read at | Any hub-side state after 22:15:21Z |

Read strictly: rows 7-8 are the strongest facts (M). Row 5's READY second
is tier B, so 754 s is a **measured** span on two stated seconds, not a
replay — and both seconds are the brief's, which is exactly the datum the
standing rule asked to be exported at landing. Hub note text is NIC
throughout; nothing hub-side was re-measured in this clone.

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 5) | 11581 s (3h13m01s) | D -> hub note (B) | D; unsplittable (row 2) — claim wait, brief read and seat work pooled; 2nd-longest of the eleven stated pairs |
| READY -> landed commit (5 -> 7) | **521 s (8m41s)** | hub note (B) -> committer (M) | D; pure lander-side queue + apply wait; the subject READY'd 5th of eleven stated seconds and committed 5th |
| landed commit -> LANDED note (7 -> 10) | **233 s (3m53s)** | committer (M) -> hub note (B) | D; the sweep leg for drain position 5 of 12 |
| **READY -> LANDED (total, 5 -> 10)** | **754 s (12m34s)** | hub note (B) -> hub note (B) | **measured** — inside the wave212 bound [154 s, 4119 s]; no interior NIC leg, because this brief states both seconds |
| filed -> LANDED note | 12335 s (3h25m35s) | D -> hub note (B) | D; a total, not a work time — 93.9% of it is the pre-READY leg |
| filed -> landed commit | 12102 s (3h21m42s) | D -> committer (M) | D |
| LANDED note -> leader probe (22:16:43Z) | 106 s (1m46s) | hub note (B) -> hub probe (B) | D; exact, because the probe second is stated |
| LANDED note vs leader probe (22:14:18Z) | -39 s (probe PRECEDES the flip) | hub note (B) -> hub probe (B) | D; the anomaly named in F7 |
| landed commit -> clone HEAD committer (2026-12-13T01:10:19Z) | 10755 s (2h59m15s) | committer (M) -> committer (M) | M-derived; a mirror-lag ceiling only, not a point |

The **233 s is not READY->LANDED**. It is the sweep leg after the lander's
squash commit, decomposing as 73 s (drain allocation: commit 22:11:04Z
against drain end 22:12:17Z) + 160 s (drain end -> the subject hub note,
22:14:57Z). The true READY->LANDED adds the 521 s the row spent READY
before its commit, which is 2.2x the sweep; quoting the sweep alone
understates this row's wait 3.2x. The subject's own wave212 cut named
this exact pooling trap and closed its chain as a bound because its READY
second was NIC (`studies/git30-wave212-landing-1212.md:205-210,307-318`);
this cycle's brief carries the second, so the bound collapses to 754 s —
inside [154 s, 4119 s], as a correct bound must.

## Cohort — the wave231 drain, 12 commits, contiguous (M; hub seconds B)

| Pos (git, first-parent) | Seat | Row id | Fill | Landed artefact | Commit | Committer UTC | SEEN+READY (B) | Hub LANDED (B) | commit->note (D) | READY->commit (D) | READY->LANDED (D) | filed (D) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git14 | t_2612122000539ec22a | fill2c | `studies/git14-wave218c-landing-1212.md` | `3a08b5a` | 22:10:42Z | 21:56:24Z | 22:14:44Z | 242 s | 858 s | 1100 s | 20:00:53Z |
| 2 | git13 | t_261212201808471538 | fill1g | `studies/git13-wave220-landing-1212.md` | `629e4e1` | 22:10:46Z | 21:56:41Z | 22:14:47Z | 241 s | 845 s | 1086 s | 20:18:08Z |
| 3 | git25 | t_2612121930168f24d9 | fill19 | `studies/git25-wave216-landing-1212.md` | `0340e38` | 22:10:53Z | 22:02:14Z | 22:14:49Z | 236 s | 519 s | 755 s | 19:30:16Z |
| 4 | git31 | t_261212204406ee442e | fill3b | `studies/git31-wave222-landing-1212.md` | `6e65602` | 22:10:59Z | 22:02:16Z | 22:14:53Z | 234 s | 523 s | 757 s | 20:44:06Z |
| 5 | **git30** | **t_261212184922dddc35** | fill7 | `studies/git30-wave212-landing-1212.md` | `f7e9a0f` | 22:11:04Z | 22:02:23Z | **22:14:57Z** | **233 s** | **521 s** | **754 s** | 18:49:22Z |
| 6 | git19 | t_2612121933057c15d2 | fill6 | `studies/git19-wave216b-landing-1212.md` | `a117055` | 22:11:08Z | 22:02:44Z | 22:15:01Z | 233 s | 504 s | 737 s | 19:33:05Z |
| 7 | git36 | t_261212195809230e78 | fill4b | `studies/git36-wave218-landing-1212.md` | `190c64a` | 22:11:13Z | 22:03:16Z | 22:15:04Z | 231 s | 477 s | 708 s | 19:58:09Z |
| 8 | git37 | t_26121219581061e07b | fill4b | `studies/git37-wave218-landing-1212.md` | `60b43ae` | 22:11:20Z | 22:03:20Z | 22:15:06Z | 226 s | 480 s | 706 s | 19:58:10Z |
| 9 | git40 | t_26121219581218e68d | fill4b | `studies/git40-wave218-landing-1212.md` | `bbda4ad` | 22:11:31Z | 22:03:24Z | 22:15:09Z | 218 s | 487 s | 705 s | 19:58:12Z |
| 10 | git1 | t_2612121734128bdb7c | fill5b | `studies/git1-wave207-landing-1212.md` | `5ce9b4c` | 22:11:46Z | NIC | NIC | NIC | NIC | NIC | 17:34:12Z |
| 11 | git3 | t_261212173414ba2553 | fill5b | `studies/git3-wave207-landing-1212.md` | `91db2a8` | 22:11:59Z | 22:08:57Z | 22:15:16Z | 197 s | 182 s | 379 s | 17:34:14Z |
| 12 | git32 | t_2612121930202eb6b1 | fill19 | `studies/git32-wave216-landing-1212.md` | `3d33a76` | 22:12:17Z | 22:09:12Z | 22:15:21Z | 184 s | 185 s | 369 s | 19:30:20Z |

Readings (git-measured order; hub and READY seconds brief):

1. **Git order and hub order agree 11/11** on the stated cells (positions
   1-9 and 11-12 map monotonically onto the eleven stated hub flips); each
   row id joins by exactly one commit (`--all --grep` = 1 each, this run),
   so ordering rests on the object graph and the row-id join, never on
   clock proximity. git1's hub second is NIC (it is not among this brief's
   eleven allocated seats); by monotonicity it would sit in the 7 s window
   between git40's 22:15:09Z and git3's 22:15:16Z — derived, not measured,
   and not used below. The subject is 5th on both clocks.
2. **The pass is READY-FIFO: 55/55 pairs concordant, 0 inversions** between
   the eleven stated SEEN+READY seconds and commit order (computed this
   run). Under the same pairs, **filing age anti-orders it 43/66** (23/66
   concordant over all twelve filed decodes): the subject filed
   3rd-oldest (18:49:22Z, after git1/git3 at 17:34Z) yet committed 5th,
   moved up by its 22:02:23Z READY — the queue key is the READY note, and
   the subject is the drain's clearest middle-of-queue witness: filed
   nearly 1h15m before git25/git31, READY'd 7-9 s after them, landed
   between them.
3. **The band falls 242 s -> 184 s, and the pacing identity explains it.**
   With drain end 22:12:17Z, lag_i = (drain_end - commit_i) + (hub_i -
   drain_end): position 1 = 95 s + 147 s = 242 s; the subject (position 5)
   = 73 s + 160 s = 233 s; position 12 = 0 s + 184 s. The commit span
   (95 s) exceeds the hub span (37 s), so later positions net LESS. This
   seat measured the opposite sign on wave212 (commit span 27 s, hub span
   32 s, band rising 148 -> 153 s,
   `studies/git30-wave212-landing-1212.md:329-339`): the direction of the
   band is decided by which span is larger, never carried across drains.
4. **The drain is not fill-aligned.** Twelve commits carry eight fills
   (fill2c, fill5b, fill1g, fill19, fill7, fill3b, fill4b, fill6) across
   twelve seats; "wave231" names the fill this refill produced, not the
   drain's membership. The subject's filed->READY leg (11581 s) is the
   drain's 2nd-longest stated leg (only git3's 16483 s is longer); that is
   a delivery/queue-entry wait ahead of SEEN, not slow landing work.
5. **Twelve rows, twelve seats, eleven zeroed.** The brief lists eleven
   seats and the probes report OPEN=0 on each; the drain carries a twelfth
   row (git1) whose hub second the brief does not state. Since the brief's
   zeroed list is per seat, the consistent reading is that git1's seat
   still held another open row after this land — an inference from the
   brief's framing, tier D, and the reason the fill filed eleven studies
   rather than twelve.

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_261212184922dddc35` returns exactly one commit
(this run, HEAD `515968e`); `git show` gives one file,
`studies/git30-wave212-landing-1212.md` +520/-0, parent `6e65602`;
`merge-base --is-ancestor f7e9a0f HEAD` exits 0; blob
`66a3b1f8f834d3146d8adb5a5519b5d1295c48d0` is identical at the landed sha
and at HEAD; the commit subject names seat git30 and the row id. PASS-ID,
not PARTIAL-NOTE.

F2. **The chain is complete on stated seconds except the claim split.**
Filed 18:49:22Z (D); SEEN+READY 22:02:23Z (B, combined); landed commit
22:11:04Z (M); LANDED note 22:14:57Z (B). Two legs remain unpinned and are
labelled, not interpolated: the brief states no claim/pulse second for
this seat (row 2, NIC), so the 11581 s filed->READY leg cannot be split
into queue wait vs seat work; and the SEEN's own second is combined with
READY. The subject's READY-named branch is gone and the landed blob names
no numeric READY sha (its READY section defers the evidence sha to the
row note and the final commit), so the READY's document form is all the
clone pins — the same E5 shape the wave212 cut recorded for its subject.

F3. **READY->LANDED is a measured 754 s, and this seat's prior bound was
right.** 521 s READY->commit + 233 s commit->LANDED note = 754 s, with no
interior NIC leg. The wave212 cut published the honest bound for its
subject — [154 s, 4119 s] — on a NIC READY second; this subject's measured
754 s sits inside that form's interval logic (above the 233 s sweep floor,
far below the 12335 s filed ceiling), which is the bound doing its job.
Any latency budget built on commit->note alone understates this row's
wait by 3.2x. Across the eleven stated pairs: READY->LANDED runs
[369 s, 1100 s], median 737 s, mean 732.4 s; the subject's 754 s is the
5th-longest — dead middle of the drain, neither helped nor hurt by its
queue position.

F4. **First-try for the subject, evidenced — not asserted.** One mainline
commit for the row id (M, `--all --grep` = 1); one file, no second commit
for the row id; no FIX exit named for git30 in this brief (B negative);
the landed file's own READY section records the suite green at landing
(`5093 passed, 4 skipped, 312 xfailed in 73.59s`, exit 0;
`studies/git30-wave212-landing-1212.md:512-520`). The subject row's brief
origin in the fill7 cycle is not recorded as BURST-404 in this brief (that
note attaches to git3/git19 of this drain), and in any case a delivery
fault ahead of SEEN is not a code FIX round.

F5. **The pass is READY-FIFO; filing age is the wrong key.** 55/55
concordant pairs between READY order and commit order, 0 inversions;
filing age gives 23/66. The subject is the cleanest single-row witness in
the middle of the queue: filed 18:49:22Z (3rd-oldest), READY 22:02:23Z
(5th of eleven, 7 s after git31 and 9 s after git25), committed 5th,
flipped 5th. A lead reading drain order as filing order would misplace
this row by two positions and misread its wait entirely.

F6. **The filed wait dwarfs the landing wait — pool them and the ranking
inverts.** Filed->READY 11581 s is 93.9% of filed->LANDED 12335 s and the
2nd-longest pre-READY leg of the eleven stated pairs (git3 longest at
16483 s). Ranked by filed->LANDED, git30 looks like the drain's
second-slowest landing; ranked by READY->LANDED it is middle (754 s vs
median 737 s). The pre-READY leg pools claim wait, brief delivery and
seat work into one unsplittable number (F2 row 2) — it measures when the
row entered the queue, not how the landing pass treated it. Any seat or
row lag ranking must split at READY, as the leg taxonomy in
`tests/test_fill23_claim_to_land_1210.py` already requires.

F7. **Two OPEN=0 probes, one of them before the wave it reports.** The
brief states both probe seconds: 22:14:18Z is **39 s before** the
subject's flip (22:14:57Z) and 26 s before the earliest stated flip
(22:14:44Z), so it cannot be the observation probe for this wave's eleven
flips; 22:16:43Z is 106 s after the subject flip and 82 s after the last
flip (22:15:21Z) and is the probe consistent with observing all of them.
A leader quoting the earlier probe as this wave's evidence would be
citing a probe that precedes its own datum.

F8. **Other open rows at freeze, cited honestly.** The BURST rows still
claimed on 404-mirror with fill10/fill3d/fill13 briefs (awaiting
BRIEF-MIRROR or a leader slice), git26's fill7 row on a BURST rc0
stall-cut at 22:06:50Z staying open for the lead, scoped landed >=997
(cycle231) and the fill's stated open >=50 / every-seat >=1 restore
target are brief tier B at the 22:16:43Z probe and are not re-measured
here. This row's own brief is readable, so no BRIEF-MIRROR wait applies
to this seat.

## Ranked conclusion (first = do first)

1. **Export the READY second (and the LANDED second) per row at landing.**
   Add note timestamps to the landing pass snapshot (`superleader/
   landing_process.py` `process_queue` def :973; per-row `RowResult`
   :347-366 carries row/branch/sha but no timestamp, re-read at HEAD
   `515968e` this run) with a test asserting the fields are emitted per
   row (red first, then green). This is this seat's standing rule —
   named in wave192 and wave207 and still open in wave212
   (`studies/git30-wave212-landing-1212.md:406-410,315-318`) — and this
   cycle is the payoff proof: the brief carried the seconds, the bound
   [154 s, 4119 s] collapsed to a measured 754 s inside four legs of
   arithmetic, and every leg above became decidable. It arrived through
   the leader's brief, not through the landing pass, so a drain whose
   brief omits a second is still a bound, and the READY second is still
   only combined with SEEN.
2. **Order and read a drain by the READY note, never by filing age, and
   publish position plus both spans beside any offset.** This drain:
   READY-FIFO 55/55, filing-age 23/66, band 242 s -> 184 s fully explained
   by the 95 s commit span against the 37 s hub span (the subject's sweep
   233 s = 73 s + 160 s). With the READY second exported (rule 1) both
   readings become readouts; without it, the queue key has to be
   reconstructed from a brief, which is what this study did.
3. **Budget READY->LANDED from the queue term, not the sweep.** This row:
   queue 521 s (69%) + sweep 233 s (31%) = 754 s. Across the eleven:
   queue term [182 s, 858 s], sweep [184 s, 242 s], total [369 s, 1100 s].
   A pass-level SLA built on commit->note understates the first row of a
   drain by 4.5x and this middle row by 3.2x.
4. **Split every wait ranking at READY.** Filed->LANDED pools queue entry
   with landing treatment: this row ranks 2nd-longest by filed->LANDED
   (12335 s) and middle by READY->LANDED (754 s). Report filed->READY and
   READY->LANDED as separate legs (the taxonomy already in
   `tests/test_fill23_claim_to_land_1210.py`), or the ranking punishes
   seats for delivery wait they did not cause.
5. **Verify the landed sha five ways before any chain cell is written** —
   `--grep` count, stat, ancestor, blob equality, parent — as done here
   for `f7e9a0f` (F1). The READY-named pre-squash sha stays NIC (branch
   gone, blob defers it), so first-try rests on the one-commit count plus
   the in-blob suite line, both named (F4).

**Winner: rule 1, executed first** — every other finding here is
downstream of the note export. This seat published a 3965 s-wide bound
one cut ago for want of one second; with the READY and LANDED seconds
emitted per row at landing, rules 2-4 become readouts instead of
replays: the queue key is a column, the band is arithmetic from two
exported spans, and the wait split at READY is the default table shape
rather than a reconstruction from a brief.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill11 brief `t_2612122219358f9217` (git30 allocation: subject row `t_261212184922dddc35` done 2026-12-12T22:14:57Z; SEEN+READY in todo 22:02:23Z; hub done window 22:14:44Z-22:15:21Z over the eleven seats with each seat's own done second and SEEN+READY second; leader probes 22:14:18Z and 22:16:43Z OPEN=0 each; BURST 404-mirror claimed rows with fill10/fill3d/fill13 briefs; git26 fill7 BURST rc0 stall-cut 22:06:50Z; scoped landed >=997, cycle231; restore target open >=50 / every-seat >=1) | 2026-12-12 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `515968e` (committer 2026-12-13T01:10:19Z), audit freeze 2026-12-13T01:19:01Z: five-way identity of `f7e9a0f`, blob equality `66a3b1f`, parent `6e65602`, the twelve-commit first-parent cohort table, `--all --grep` hit counts (1 per row id), seat-branch absence, row-id decodes, `git log --all -- studies/git30-wave231-landing-1212.md` = 0 lines, `ls studies \| grep -c wave231` = 9, UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed file `studies/git30-wave212-landing-1212.md` (commit `f7e9a0f`, committer 2026-12-12T22:11:04Z, +520/-0): 5-part FIRST-GO note (lines 57-128), evidence table (lines 166-189), legs and pooling trap (lines 191-210), the [154 s, 4119 s] bound (lines 307-318), ranked conclusion (lines 388-430), READY section (lines 507-520) with in-blob branch `burst/t_261212184922dddc35` and the in-blob suite line | 2026-12-12 | tool (within 60d) |
| S4 | Wave231 sibling studies landed before this audit, each citing the subject row's cells: `studies/git14-wave231-landing-1212.md:231`, `studies/git13-wave231-landing-1212.md:212`, `studies/git19-wave231-landing-1212.md:221`, `studies/git36-wave231-landing-1212.md:245` (all read at HEAD this run) | 2026-12-12 | tool (within 60d) |
| S5 | This seat's prior cuts: `studies/git30-wave207-landing-1212.md` (commit `c5256c1`, 2026-12-12: band identity, READY-export rule) and `studies/git30-wave192-landing-1212.md` (2026-12-12: first standing-rule statement), as cited inside S3 | 2026-12-12 | tool (within 60d) |
| S6 | `tests/test_fill23_claim_to_land_1210.py` (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method (validated 2026-12-10) and the claim->READY->commit->LANDED leg taxonomy this study's legs follow | 2026-12-12 | method (within 2y) |
| S7 | `burst/supervisor.py:102-106` and `.gitignore:7-8` (read at HEAD this run): `notes_of` drops note `at`, and the local board path is gitignored, so hub note seconds are tier B via the brief and never re-measured in this clone | 2026-12-13 | tool (within 60d) |
| S8 | `superleader/landing_process.py:347-366, 973` and `superleader/land_gate.py:1-6` (read at HEAD `515968e` this run): the landing pass whose `RowResult` carries row/branch/sha but no timestamp, which rule 1 extends; the gate rule that no FIX may follow the newest READY (K05) | 2026-12-13 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py` (read at HEAD this run): the 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-13 | tool (within 60d) |
| S10 | This worktree's pre-existing unstaged `opencode.json` harness edit (provider/model seat configuration, observed at claim time): never staged by this row, per this seat's standing CHECK note | 2026-12-13 | tool (within 60d) |

Ten dated sources; tool sources S1-S5, S7-S10 are within 60 days of
2026-12-13, method source S6 within 2 years. Hub note seconds
(SEEN+READY, LANDED, probes) are brief tier B (S1); the claim/pulse
second for this seat is NIC in this brief and is never interpolated.
Nothing hub-side was re-measured in this clone and no number above rests
on an invented timestamp.

## Risks

- Every hub second in this study is brief tier B; the 754 s is arithmetic
  on two stated seconds, not a replay. If a hub export disagrees with the
  22:14:57Z flip or the 22:02:23Z READY, F3 and rule 3 must be re-issued,
  not patched.
- The subject SEEN second is combined with READY and the claim/pulse
  second is NIC, so the 11581 s filed->READY leg is a pooled interval,
  not a measured work time (F2, F6).
- n=12 commits, n=11 stated pairs. The READY-FIFO reading (55/55) rests on
  eleven READY seconds from one brief; the cohort medians are over the
  same eleven. All are reported as such.
- git1's hub second is NIC, so the twelve-commit cohort has eleven hub
  cells; the inferred 7 s window for its flip is derived, unused above,
  and marked.
- The band direction rests on the pacing identity, which is arithmetic
  under order-preserving clocks; it is not a replay of the lander's
  internals, and the queue term is measured from stated seconds, not read
  from the lander's queue file (that file is hub-side and absent here).
- Other-open-row states (BURST 404-mirror claims, git26's rc0 stall-cut,
  scoped landed >=997, open >=50 target) are brief tier B at the
  22:16:43Z probe; the git-visible drain is the only later work this
  audit read.

## FILES

studies/git30-wave231-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave231-landing-1212.md`
  — red first (exit 2, no file), green count carried on the READY note
  below (floor >= 5); the count is re-measured after every restatement of
  that note, since the note itself carries dated lines.
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave231-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Full suite: `python3 -m pytest -q` — last line carried on the READY
  note. This row adds no code, so the count must match the pre-write
  baseline at this clone's HEAD; the baseline was started before this
  write and both counts are reported on the READY note.
- `git status --porcelain` — shows only the pre-existing unstaged harness
  `opencode.json` edit, which is not this row's; every commit this row
  made touches this one studies file only (`git show --stat`, per commit).

## READY

READY: branch `burst/t_2612122219358f9217`; evidence commit: the first
commit that adds this file — its sha is recorded on the line below after
the commit, and on the row note (the supervisor pushes). One new file:
`studies/git30-wave231-landing-1212.md`.

- Evidence commit:
  `cd9f08994ec80faf6ab1ffb16c4a3c64f867483a` (first commit adding this
  file; the final commit re-states this READY line only)

CHECK output (measured 2026-12-13, re-run after this restatement): brief
CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave231-landing-1212.md` = 33 (exit 0, floor >= 5,
re-measured after this restatement); freshness
`python3 tools/study_freshness_check.py
studies/git30-wave231-landing-1212.md` = exit 0, `dated=18
oldest=2026-12-10 reference=2026-12-13`; full suite
`python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed`
(exit 0). Durations are run-variable across every run of this row (201.80s
for the pre-write baseline at this clone's HEAD, then 246.98s for the
checker sub-agent's independent run) while the counts are identical on
both and match the subject's own in-blob landing-time line.
`git status --porcelain` then shows only the pre-existing unstaged
harness `opencode.json` edit, never staged by this row; every commit this
row made touches this one studies file only.
