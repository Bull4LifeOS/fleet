# git37 wave231 landing 2026-12-12: seat git37's fill4b row t_26121219581061e07b closes to a MEASURED READY->LANDED of 706 s (480 s queue + 226 s sweep) at drain position 8 of 12, dead-centre of the fill4b trio whose three rows filed 3 s apart and LANDED within 3 s of each other in total latency, while its claim/pulse leg and its separate SEEN second stay NIC and its landed artefact's own CHECK numbers reproduce verbatim one generation later

Study date: 2026-12-13 (audit run crossed UTC midnight; HEAD committer is still
2026-12-12) · Seat: git37 · Subject row: `t_26121219581061e07b` (SL-GOAL fill4b,
cycle218 replacements — this seat's own just-landed row, hub done
2026-12-12T22:15:06Z, landed as commit `60b43ae`) · This row:
`t_2612122219425b626d` (SL-GOAL fill11, cycle231 replacements, filed
2026-12-12T22:19:42Z decoded).

FILES: studies/git37-wave231-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git37-wave231-landing-1212.md` was absent in this worktree (`ls`
  exit 2) and `git log --all --oneline -- studies/git37-wave231-landing-1212.md`
  returned 0 lines, so no sibling row landed this file first. Three wave231
  sibling studies already exist in-tree (`git13-wave231`, `git14-wave231`,
  `git19-wave231`) and each already tables this subject row in its cohort —
  that is corroboration, not a stand-down: none of them is this seat's
  allocated file. This seat does not stand down.
- The subject row's landing is clean: exactly one `--all --grep` hit for the
  row id and exactly one commit touching the artefact path (this run), one
  file in the commit, and this brief names no FIX round for any of the eleven
  seats it lists. The subject's own landed artefact
  `studies/git37-wave218-landing-1212.md` deliberately carries no self-sha
  (its handoff at lines 553-565: the sha is read at READY time and written on
  the row note, never inside the file), so there is no in-blob branch/sha line
  to check here — the branch is this worktree's own naming convention
  `burst/<row id>` and the landing commit is pinned by five-way identity
  below (F1). No brief-not-readable / BRIEF-MIRROR wait applies to this seat;
  the brief's BURST 404-mirror claimed rows (fill10/fill3d/fill13 briefs) and
  the git26 fill7 BURST rc0 stall-cut at 22:06:50Z are other rows, cited and
  not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration (provider/model written by this seat's environment before
  this row's first edit), never staged by this row — the same edit recorded by
  this seat's subject artefact (`studies/git37-wave218-landing-1212.md:16-19,541-544`)
  and by the git14 sibling (`studies/git14-wave231-landing-1212.md:30-34`).

Brief CHECK red first (2026-12-13, before this write):
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave231-landing-1212.md`
exits 2 (no such file). The measured count on the READY note below is the
green run.

## Freezes (stated, never smoothed)

- Subject row filed 2026-12-12T19:58:10Z (row-id decode, tier D) — itself the
  refill row of the wave218 cycle its own artefact audited (filed 149 s after
  the 19:55:41Z probe, `studies/git37-wave218-landing-1212.md:179,206`).
- Subject SEEN+READY `todo` at 2026-12-12T22:03:20Z (tier B, this brief);
  landed commit committer 2026-12-12T22:11:20Z (tier M, `60b43ae`:
  `2026-12-12T17:11:20-05:00`); hub LANDED flip 2026-12-12T22:15:06Z (tier B).
- Wave231 drain, git clock (tier M): commits 22:10:42Z-22:12:17Z (95 s span),
  twelve commits contiguous in first-parent order (sibling measurement,
  `studies/git14-wave231-landing-1212.md:42-44`, re-verified for this row's
  parent/child below). Hub clock (tier B): flips 22:14:44Z-22:15:21Z (37 s
  span), eleven seats stated.
- Leader probes (tier B, this brief): 22:14:18Z and 22:16:43Z, OPEN=0 on each
  of the eleven listed seats. The first probe precedes this subject's flip by
  48 s (F7).
- Clone HEAD freeze: `ba8c4b8a621952bef9abf81da45791ba31f86dea`, committer
  2026-12-12T18:57:45-05:00 = 23:57:45Z (git, tier M) — the git14 wave231
  landing commit. Audit run 2026-12-13T00:04Z-00:07Z (`date -u`, this run);
  baseline full suite at this HEAD before the first edit returned the counts
  carried in S9 below.
- This row filed 2026-12-12T22:19:42Z (decode, tier D) — 276 s after the
  subject's LANDED flip, which is why this study exists.
- Brief context at the 22:16:43Z probe (tier B, quoted not re-measured): BURST
  rows still claimed on 404-mirror (fill10/fill3d/fill13 briefs; mirrors
  arriving); git26 fill7 row on a BURST rc0 stall-cut 22:06:50Z stays open for
  the lead; scoped landed >=997 (cycle231); restore target open >=50 and
  every-seat >=1.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`, this checkout) names
`tools/test_study_door.py` as this note's check; that path does not exist here
(`ls` exits 2, this run; the absence is recorded in-tree at
`tests/test_fill12_cohort_completion_1210.py:93`), so per this seat's standing
precedent (`studies/git37-wave218-landing-1212.md:21-27`) the note ships
inside the deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill11 git37 allocation: audit this seat's own just-landed row
  `t_26121219581061e07b` (hub done 2026-12-12T22:15:06Z; SEEN+READY todo
  22:03:20Z) from hub row/note evidence to dated sources plus one ranked
  conclusion: its note chain (claim/BURST-404 -> pulse -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs
  FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do
  first). One new file, this slug; nothing else changes.
- **BEST:** extend this seat's own wave218 method rather than importing the
  git14 sibling's cohort-first form: verify the landing five ways from git,
  keep the two clocks apart, then re-run the subject artefact's own named
  CHECK commands at the current HEAD and grade its numbers separately from
  its prose — the exact test the wave218 artefact applied to its predecessor
  (its F6/F7) and the one its own rank-1 rule demanded. The gap this cut
  fills: the subject row is the first on this seat's line whose READY second
  is stated at all (wave218 closed its subject READY->LANDED as a bound), so
  the latency becomes arithmetic — while its claim/pulse second and its
  separate SEEN second remain unstated, which the git14/git36 legs of the
  same brief do carry. No new tool.
- **DATA:** measured this run at HEAD `ba8c4b8` (committer 22:57:45Z on
  2026-12-12). Subject commit
  `60b43aeba84d15bcd7f9ba72724a0f5670cb9675` (committer 22:11:20Z), parent
  `190c64a` (git36, measured), child `bbda4ad` (git40, whose parent is
  `60b43ae`, measured), one file `studies/git37-wave218-landing-1212.md`
  +569/-0 (568 lines by `wc -l` at HEAD), blob
  `137d3be5619f8e0fbc529bbac5e5628a88c92138` identical at the commit and at
  HEAD, empty diff to HEAD, ancestor of HEAD (exit 0), exactly one
  `--all --grep` hit and one path commit for the subject row, no
  `*195810*` ref surviving. Subject artefact CHECK re-run at HEAD: its
  predecessor `studies/git37-wave206-landing-1212.md` greps 50 date lines /
  66 occurrences and freshens exit 0 with `dated=22 oldest=2026-12-09
  reference=2026-12-12` (in Findings, not Sources, per the subject's own
  rank-1 rule); baseline suite at this HEAD before any edit:
  `5093 passed, 4 skipped, 312 xfailed`. Hub seconds come from this brief
  only — `notes_of` drops note `at` (`burst/supervisor.py:102-106`) — so every
  hub second is tier B. Row-id decode method:
  `tests/test_fill23_claim_to_land_1210.py:147`.
- **PLAN:** (1) stand-down + brief CHECK red; (2) five-way identity of
  `60b43ae` plus parent/child position replay; (3) evidence table grading
  each chain leg, with NIC stated where the brief is silent (claim/pulse,
  separate SEEN, READY sha); (4) legs on labelled inputs (stdlib datetime,
  this run) and the fill4b trio table; (5) re-run the subject artefact's
  CHECK numbers at this HEAD; (6) findings, scored ranked conclusion with a
  named winner, dated sources, Risks, CHECK + freshness + full suite;
  (7) reader + checker sub-agents for read-back and the run.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave231-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and NIC cells named, LANDED second 22:15:06Z (B) with
  landing sha `60b43ae…` identified five ways (M); READY->LANDED stated as the
  measured 706 s (B,B) decomposed 480 s + 226 s; first-try graded on counted
  evidence; subject artefact CHECK numbers re-run and graded numbers-vs-prose;
  >=5 dated sources inside thresholds (freshness exit 0); ranked conclusion
  winner first; every commit this row makes touches this one studies file
  only and `git status --porcelain` then shows nothing but the pre-existing
  harness `opencode.json` edit; full suite green with its count on the RESULT
  line.

## Question

The subject row is this seat's own fill4b row, filed 2026-12-12T19:58:10Z (D),
SEEN+READY todo 2026-12-12T22:03:20Z (B), committed 22:11:20Z (M) at position
8 of the twelve-commit wave231 drain, flipped done 22:15:06Z (B). What is its
honest note chain, what is its READY->LANDED, was it first-try, does the
artefact it landed survive the re-run test its own text prescribes — and what
does the middle row of a three-row fill whose members filed 3 s apart say
about reading a drain?

Answer, up front: the landing is on main, verified five ways (F1); the chain
is complete from SEEN+READY onward but its claim/pulse leg and its separate
SEEN second are NIC for this seat in this brief (F2) — the two legs the
git36/git14 allocations of the same brief do state; **READY->LANDED is a
measured 706 s (11m46s), not a bound**, decomposing as 480 s READY->commit
queue plus a 226 s commit->note sweep, so a commit->note-only budget
understates this row's wait 3.1x (F3); **first-try** on counted evidence (F4);
the fill4b trio (git36/git37/git40) filed within 3 s, READY'd within 8 s, and
landed with total latencies spanning only 3 s (708/706/705 s) inside a drain
whose eleven stated latencies span 731 s — within-fill position is
cadence-set, not seat-set (F5); the subject artefact's own CHECK numbers
reproduce verbatim at this HEAD (50 lines / 66 occurrences; freshness summary
identical; suite counts identical to its in-blob line), and unlike its
predecessor it carries no prose-vs-output defect of the kind it graded (F6);
and the first leader probe (22:14:18Z) precedes this flip by 48 s, so only
the 22:16:43Z probe (+97 s) can be this wave's observation probe (F7).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `ba8c4b8`, freeze
23:57:45Z on 2026-12-12), **B** (brief-relayed: this row's fill11 brief; the
hub board is not in this clone), **D** (derived: row-id first-12-digits
YYMMDDHHMMSS UTC decode per `tests/test_fill23_claim_to_land_1210.py:147`, or
stdlib `datetime` subtraction on labelled inputs, computed this run),
**B-text** (quoted by a file inside this clone) or **NIC** (searched for, not
found; never interpolated). Two clocks are kept apart: `commit_at` (committer
UTC, M) and `note_at` (hub note, B). Landing identity is tested five ways:
`--all --grep` hit count, `git show` stat, parent/child chain,
`merge-base --is-ancestor`, and blob equality commit vs HEAD.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_26121219581061e07b` (digits `261212195810`) | 2026-12-12T19:58:10Z | D (decode) | Filing clock; also the wave218 refill row, filed 149 s after the 19:55:41Z probe (B-text, subject artefact :179,206) | Claim time or claimant |
| 2 | Claim / BURST / pulse flip to todo | **not stated for this seat in this brief** (git36's allocation states a 21:02:05Z pulse; git14's states 21:17:02Z) | NIC | Only that the row was todo by row 3 | Any split of the 7510 s filed->READY leg into queue vs work |
| 3 | SEEN note (`SEEN: pytest on the branch: …`, produced at `burst/supervisor.py:537`) | not separated from READY; brief states one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 22:03:20Z | The SEEN's own second |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present, 5-part (`studies/git37-wave218-landing-1212.md:21-76`) | B-text (in blob) | The landed attempt carried the FIRST-GO note | That the kit's named door test ran — `tools/test_study_door.py` absent (this run) |
| 5 | READY note (at/by/sha) | **at 2026-12-12T22:03:20Z** (B); by the git37 seat; branch `burst/t_26121219581061e07b`; READY-named sha **not carried in the artefact by design** (subject artefact :553-565) | B (at) / NIC (sha) | The row self-flagged READY 480 s before its landed commit | The pre-squash branch tip it named |
| 6 | FIX round(s) after READY | none named in this brief for this row; exactly one `--all --grep` hit and one path commit in the clone (M) | B negative / M negative | No hold condition fired at the 23:57:45Z freeze | A hub-side FIX stream — unpublished in this clone; see F4 |
| 7 | Landed commit naming seat git37 + row id | **`60b43aeba84d15bcd7f9ba72724a0f5670cb9675`**, committer 2026-12-12T22:11:20Z, parent `190c64a…` (git36), child `bbda4ad…` (git40, parent = this sha), drain position 8 of 12, one file +569/-0 | M | This drain's landing commit for this row exists in the clone; position pinned by the parent/child chain, not by clock proximity | Any note-leg second |
| 8 | Squash equivalence | blob `137d3be5619f8e0fbc529bbac5e5628a88c92138` identical at `60b43ae:` and at `HEAD:`; diff to HEAD 0 bytes; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed | That no later row re-touched the file (one path commit, row 6) |
| 9 | Pre-land seat branch | no `*195810*` ref survives (`for-each-ref`, this run) | M (absence) | The seat branch was pruned after the squash | The pre-squash tip — NIC, and by the artefact's own handoff design unrecoverable from the blob |
| 10 | Hub LANDED flip | 2026-12-12T22:15:06Z | B (brief) | Position on the hub clock; commit->note 226 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha/at | hub-side note not in clone; the commit it recorded is `60b43ae…` | NIC (note) / M (commit) | The sha a LANDED note for this row must have recorded is pinned five ways | The note's own text |
| 12 | Landing-time suite for the subject | in-blob `5093 passed, 4 skipped, 312 xfailed` (subject artefact :527-528, its HEAD `6f0e39b`); baseline re-run at HEAD `ba8c4b8` this run returns identical counts (S9) | B-text / M (re-run) | The row landed green at its freeze, and the counts are invariant across the landings between the two HEADs | A count at any other commit |
| 13 | Leader OPEN=0 probes | 22:14:18Z (48 s **before** this flip) and 22:16:43Z (97 s after) | B | The seat was zeroed by this wave; only the second probe can observe this row's flip (F7) | The probes' scope beyond the eleven listed seats |
| 14 | Audit freeze for this study | HEAD `ba8c4b8` committer 2026-12-12T23:57:45Z; audit run 2026-12-13T00:04Z-00:07Z | M | The state every M cell above was read at | Any hub-side state after 22:15:21Z (last stated flip) |

Read strictly: rows 7-8 are the strongest facts (M). Row 2 is the weakest cell
in this seat's chain — not because the leg is long, but because this brief
states the pulse second for git36 and git14 and not for git37, so the 7510 s
filed->READY leg cannot be split for this row (F2, rule 1 below).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 3/5) | 7510 s (2h05m10s) | D -> hub note (B) | D; claim + pulse + work inseparable (row 2 NIC) — 91.4% of filed->LANDED |
| SEEN+READY -> landed commit (5 -> 7) | **480 s (8m00s exactly)** | hub note (B) -> committer (M) | D; pure lander queue + apply wait |
| landed commit -> LANDED note (7 -> 10) | **226 s (3m46s)** | committer (M) -> hub note (B) | D; the sweep leg at drain position 8 of 12 |
| **READY -> LANDED (total, 5 -> 10)** | **706 s (11m46s)** | hub note (B) -> hub note (B) | **measured** — both seconds stated in the brief |
| filed -> landed commit (1 -> 7) | 7990 s (2h13m10s) | D -> committer (M) | D |
| filed -> LANDED note (1 -> 10) | 8216 s (2h16m56s) | D -> hub note (B) | D; a total, not a work time |
| LANDED note -> probe 22:16:43Z (10 -> 13) | 97 s | hub note (B) -> hub probe (B) | D; exact, probe second stated |
| LANDED note -> probe 22:14:18Z | -48 s (probe PRECEDES the flip) | hub note (B) -> hub probe (B) | D; the F7 anomaly for this row |
| LANDED note -> this row filed (10 -> refill) | 276 s | hub note (B) -> D | D; seat-zero -> refill reaction for the wave231 cycle |
| landed commit -> clone HEAD committer (23:57:45Z) | 2805 s (46m45s) | committer (M) -> committer (M) | M-derived; a mirror-lag ceiling only |

The 226 s is not READY->LANDED. It is the sweep after the lander's squash
commit. The subject's own previous cut closed READY->LANDED as the bound
(180 s, 8289 s] because its READY second existed in no carrier
(`studies/git37-wave218-landing-1212.md:204,288-296`); this cycle's brief
carries the second, so the bound retires into arithmetic — the same payoff
the git14 sibling records from the other end of the drain
(`studies/git14-wave231-landing-1212.md:214-221,308-316`).

## The fill4b trio — a natural control inside the drain (M order; hub seconds B)

The drain's positions 7-9 are the three fill4b rows, filed 1-2 s apart
(row-id decodes) and READY'd 4 s apart (brief seconds). Position is pinned
here by the measured parent/child chain `190c64a -> 60b43ae -> bbda4ad`
(parent and child verified this run, row 7), not by the sibling table alone.

| Seat | Row id | Filed (D) | SEEN+READY (B) | Commit (M) | Hub LANDED (B) | filed->READY | READY->commit | commit->note | READY->LANDED |
|---|---|---|---|---|---|---|---|---|---|
| git36 | t_261212195809230e78 | 19:58:09Z | 22:03:16Z | 22:11:13Z (`190c64a`) | 22:15:04Z | 7507 s | 477 s | 231 s | 708 s |
| **git37** | **t_26121219581061e07b** | **19:58:10Z** | **22:03:20Z** | **22:11:20Z (`60b43ae`)** | **22:15:06Z** | **7510 s** | **480 s** | **226 s** | **706 s** |
| git40 | t_26121219581218e68d | 19:58:12Z | 22:03:24Z | 22:11:31Z (`bbda4ad`) | 22:15:09Z | 7512 s | 487 s | 218 s | 705 s |

Readings (computed this run on the labelled inputs):

1. **The trio is one cadence event, not three seat performances.** Filed span
   3 s, READY span 8 s, commit span 18 s, hub span 5 s. Every leg of git37
   sits within 7 s of both siblings: filed->READY 7510 s against 7507/7512 s;
   READY->LANDED 706 s against 708/705 s — a **3 s spread** inside a drain
   whose eleven stated READY->LANDED values span 369-1100 s (731 s spread,
   median 737 s, mean 732.4 s, this run). Any seat ranking built on these
   three rows would be ranking the drain's commit gaps (7 s, then 11 s), not
   the seats.
2. **The queue term is flat across the trio; the sweep term carries the
   position effect.** READY->commit runs 477/480/487 s while commit->note
   falls 231/226/218 s. The trio's total-latency order (705 < 706 < 708)
   inverts its READY order exactly because the falling sweep outweighs the
   slightly rising queue — the pacing identity the git14 sibling derives for
   the whole drain (95 s commit span vs 37 s hub span,
   `studies/git14-wave231-landing-1212.md:256-265`), visible here at n=3
   with no other variable moving.
3. **git37 is the median of its control group on every clock** — middle in
   filing, READY, commit, LANDED and total latency. That makes this row the
   drain's cleanest single-row representative: its 706 s is 31 s below the
   eleven-row median (737 s) and its 480 s queue term sits 24 s below the
   queue median (504 s), both well inside the cohort ranges (queue
   [182 s, 858 s], sweep [184 s, 242 s], this run).

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_26121219581061e07b` returns exactly one commit (this
run, HEAD `ba8c4b8`); `git show` gives one file,
`studies/git37-wave218-landing-1212.md` +569/-0, parent `190c64a`;
`git show` on the child `bbda4ad` names `60b43ae…` as its parent, pinning
drain position 8 of 12 from the object graph; `merge-base --is-ancestor
60b43ae HEAD` exits 0; blob `137d3be…` is identical at the landed sha and at
HEAD with an empty diff. PASS-ID, not PARTIAL-NOTE. Mirror-lag ceiling: the
commit was in this clone by the HEAD committer freeze 23:57:45Z, bounding lag
at <= 2805 s — looser than the git14 sibling's 925 s because this audit ran
later, and stated as a ceiling, not a point.

F2. **The chain is complete from SEEN+READY onward; exactly two legs stay
NIC, and both are this seat's cells.** (a) The claim/pulse second: this brief
states git36's pulse (21:02:05Z, the longest silent-todo recovery) and
git14's pulse flip (21:17:02Z) but no pulse second for git37, so the 7510 s
filed->READY leg is an undifferentiated queue-plus-work total. (b) The
separate SEEN second: the brief states one combined `SEEN+READY` second for
every seat, so the SEEN the supervisor posts at `burst/supervisor.py:537`
immediately before its READY at :538 has no own second anywhere. Every other
leg is stamped: filed (D), SEEN+READY (B), commit (M), LANDED (B). This is
the first cut on this seat's line with a measured READY->LANDED — the
wave218 artefact closed the same question as a bound (180 s, 8289 s] — and
the remaining NIC cells are precisely the two the standing export rule names.

F3. **READY->LANDED is a measured 706 s; the sweep is 32% of it.** 480 s
READY->commit + 226 s commit->LANDED note = 706 s, no interior NIC leg. The
480 s queue term is exactly 8m00s on stated seconds. Across the eleven
stated pairs (this run): queue term [182 s, 858 s] (median 504 s), sweep
[184 s, 242 s] (median 233 s), total [369 s, 1100 s] (median 737 s, mean
732.4 s). A budget built on commit->note alone understates this row's wait
3.1x (706/226) and the drain's first row's wait 4.5x — the pooling trap the
subject's own wave207 reading named and this brief makes decidable
(`studies/git14-wave231-landing-1212.md:214-221`).

F4. **First-try, evidenced on counted negatives.** One mainline commit names
the row id (M); one commit touches the artefact path (M); no surviving
`burst/t_26121219581061e07b` ref and no salvage commit (M absence); the brief
names no FIX round for any of its eleven seats (B negative); the artefact
carries one STUDY note and no FIX text (B-text); its in-blob suite line
records green at landing and the identical counts reproduce at this run's
baseline (row 12). Stated limit, as the subject artefact stated its own
(:303-305): the hub FIX-note stream is unpublished in this clone, so "no FIX
was ever posted" is stronger than this file claims — what is counted is that
no FIX left a second commit, a salvage, or a named hold.

F5. **Within a fill, drain position is cadence, not seat.** The trio table
above: three rows filed 3 s apart, READY'd 4 s apart, totals 708/706/705 s.
The drain-wide READY-FIFO reading (55/55 concordant pairs, 0 inversions,
sibling measurement at `studies/git14-wave231-landing-1212.md:248-255,328-335`)
predicts the trio's commit order from its READY order exactly; the trio adds
that the latency *values* are fill-local constants to within 3 s. A lead
comparing git36/git37/git40 seat-by-seat on this wave would be comparing
commit gaps of 7 s and 11 s. The honest unit of comparison is the fill (or
the drain), never the seat, on a single wave.

F6. **The subject artefact's CHECK numbers reproduce verbatim; its prose
this time agrees with them.** Re-run at HEAD `ba8c4b8` this run:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave206-landing-1212.md`
= 50 date lines, 66 date occurrences — exactly the values the wave218
artefact recorded for its predecessor (:183, :308-311). The freshness tool on
that predecessor exits 0 and prints the same summary the wave218 artefact
quoted (`dated=22 oldest=2026-12-09 reference=2026-12-12`): the two prose
defects the wave218 cut graded (its F6) are unchanged because the blob is
immutable — the numbers were always right, the prose describing them was
wrong, and no later landing repaired prose. The baseline suite at this HEAD
returns `5093 passed, 4 skipped, 312 xfailed`, identical counts to the
subject artefact's in-blob line at its own HEAD seven-plus landings earlier.
And the subject artefact itself freshens clean with no STALE line and an
`oldest=` equal to its reference date — this seat's rank-1 rule from wave218
(keep quoted measurement strings out of a Sources section; derive prose from
the literal output line) was followed by its own author one generation on.
Grade: numbers 3 of 3 reproduced; prose defects in the predecessor persist
as graded, not new ones.

F7. **The 22:14:18Z probe precedes this flip by 48 s.** For this row the
earlier OPEN=0 probe cannot be the observation probe: 22:14:18Z is 48 s
before the 22:15:06Z flip, while 22:16:43Z is 97 s after it. The same
26 s-earliest-flip anomaly the git14 sibling records drain-wide
(`studies/git14-wave231-landing-1212.md:354-362`) holds seat-locally. A
leader quoting the first probe as this wave's seat-zeroing evidence would be
citing a probe that precedes its own datum; the second probe is the only
consistent observation, and it lags the subject's flip by 97 s — inside the
sweep, not after a refill.

F8. **Other open rows at freeze, cited honestly.** The BURST rows still
claimed on 404-mirror (fill10/fill3d/fill13 briefs, mirrors arriving),
git26's fill7 row on the BURST rc0 stall-cut at 22:06:50Z staying open for
the lead, scoped landed >=997 (cycle231), and the restore target open >=50 /
every-seat >=1 are brief tier B at the 22:16:43Z probe and are not
re-measured here. This row's own brief is readable, so no BRIEF-MIRROR wait
applies to this seat; the subject row's brief origin is not recorded as a
404 in this brief (unlike git3/git19 of the same drain), and this file does
not upgrade that silence into a claim.

## Ranked conclusion (first = do first)

Weights inherited unchanged from this seat's wave218 audit so scores stay
comparable across the seat's line (`studies/git37-wave218-landing-1212.md:371-373`):
comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt today), measurability
0.30. Scores 1-5, justified by F1-F8. A tie at ranks 2-3 is ordered by cost —
the cheaper rule first.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Export per-row clock seconds at landing — claim/pulse, SEEN and READY as separate fields, not one combined second** — in the landing pass snapshot loop (`superleader/landing_process.py` `process_queue` :973; `RowResult` :347 carries row/branch/sha but no timestamp, re-read this run) with a test asserting the fields emit per row (red first, then green). This cycle's brief proves the payoff: with READY and LANDED seconds stated, F3 is arithmetic and wave218's bound retires; the two cells still NIC for this seat (F2) are exactly a missing pulse second and the combined SEEN+READY second. Standing rule on this seat's line for the sixth consecutive cut — now with the missing fields named seat-locally instead of in general | 5 | 4 | 5 | **4.70** |
| 2 | **Re-run a landed artefact's named CHECK commands at the audit HEAD and grade numbers separately from prose** — the wave218 method, re-applied here: 50 lines / 66 occurrences, the identical freshness summary, and `5093 passed, 4 skipped, 312 xfailed` all reproduce at HEAD `ba8c4b8` (F6), while the predecessor's two prose defects persist unchanged in its immutable blob. Cheap, no code change, and the only test that separates a measured artefact from a placeholder one | 4 | 5 | 5 | **4.60** |
| 3 | **Budget READY->LANDED from queue + sweep, publishing both spans beside any offset** — measured here 480 s + 226 s = 706 s (F3); drain-wide queue [182 s, 858 s] vs sweep [184 s, 242 s]. A commit->note-only SLA understates this row 3.1x. Depends on rule 1's export for the READY term beyond brief-carried seconds, hence ranked below it despite equal comparability | 5 | 4 | 4 | **4.60** |
| 4 | **Compare rows within their fill/cohort, never seat-by-seat on one wave** — the fill4b trio's totals span 3 s (708/706/705 s) inside a drain spanning 731 s (F5); a seat ranking on this wave ranks commit gaps of 7 s and 11 s. Publish the cohort (fill) beside any per-seat latency | 4 | 5 | 4 | **4.30** |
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
| S1 | This row's fill11 brief (git37 allocation: subject row done 2026-12-12T22:15:06Z; SEEN+READY todo 22:03:20Z; hub done window 22:14:44Z-22:15:21Z; probes 22:14:18Z and 22:16:43Z OPEN=0; git36 pulse 21:02:05Z named longest silent-todo recovery; BURST 404-mirror rows; git26 stall-cut 22:06:50Z; scoped landed >=997 cycle231) | 2026-12-12 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `ba8c4b8` (committer 2026-12-12T23:57:45Z): five-way identity of `60b43ae`, parent `190c64a`, child `bbda4ad` naming `60b43ae` as parent, blob equality, empty diff, ancestor check, one-hit grep counts, no surviving `*195810*` ref, stand-down probes, UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed artefact `studies/git37-wave218-landing-1212.md` (commit `60b43ae`, committer 2026-12-12T22:11:20Z, +569/-0): STUDY note lines 21-76, evidence lines 164-196, bound legs lines 198-211, findings F6/F7 lines 307-337, ranked rules lines 369-407, handoff lines 553-565 carrying no self-sha by design | 2026-12-12 | tool (within 60d) |
| S4 | Subject's predecessor artefact `studies/git37-wave206-landing-1212.md` re-read this run at HEAD `ba8c4b8`: brief CHECK grep and the freshness tool re-run against it (values in F6), the artefact whose prose defects the subject graded | 2026-12-12 | tool (within 60d) |
| S5 | Sibling wave231 studies in-tree at HEAD `ba8c4b8`: `studies/git14-wave231-landing-1212.md` (cohort table lines 225-238, READY-FIFO 55/55 lines 248-255, probe anomaly lines 354-362), `studies/git13-wave231-landing-1212.md` row 8 tabled with the same seconds | 2026-12-12 | tool (within 60d) |
| S6 | `burst/supervisor.py` lines 102-106, 530-538 (read at HEAD this run): `notes_of` drops note `at`; the SEEN note text and the READY note form posted only when `trc == 0` | 2026-12-12 | tool (within 60d) |
| S7 | `superleader/landing_process.py` lines 347, 973 and `superleader/land_gate.py` line 110 (read at HEAD this run): the landing pass whose `RowResult` carries no timestamp, which rule 1 extends; the gate whose READY/FIX/sha form the chain legs assume | 2026-12-12 | tool (within 60d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147` (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method used for every D filing clock | 2026-12-12 | method (within 2y) |
| S9 | Baseline full-suite run at HEAD `ba8c4b8` before any edit this row made: `5093 passed, 4 skipped, 312 xfailed` (exit 0) — counts identical to the subject artefact's in-blob landing-time line (S3) | 2026-12-13 | measured (within 60d) |
| S10 | `tools/study_freshness_check.py` header lines 4-8 (read at HEAD this run): the dated-source definition and 60-day / 2-year freshness thresholds used for the age classes above, plus `burst/KIT_PREAMBLE.txt:17` and `tests/test_fill12_cohort_completion_1210.py:93` recording the absent study-door test | 2026-12-12 | tool (within 60d) |

Ten dated sources; tool sources S1, S3-S7 and S10 are within 60 days of the
2026-12-13 reference, measured sources S2 and S9 are this run, method source
S8 within 2 years. No Sources line above carries a second date: measurement
strings from re-runs live in F6 and CHECK, per the subject artefact's own
rank-1 rule. Hub seconds are brief tier B (S1); nothing hub-side was
re-measured in this clone and no number above rests on an invented timestamp.

## Risks

- Every hub second is brief tier B; the 706 s is arithmetic on two stated
  seconds (22:03:20Z, 22:15:06Z), not a replay. If a hub export disagrees
  with either, F3 and rules 1/3 must be re-issued, not patched.
- Row 2 (claim/pulse) is NIC for this seat: the 7510 s filed->READY leg mixes
  queue wait, claim reaction and build with no carrier to split it, and the
  91.4% share in the legs table inherits that limit.
- The SEEN second is combined with READY (row 3): supervisor code order
  (`burst/supervisor.py:537-538`) posts SEEN immediately before READY, so the
  combined second bounds the SEEN-to-READY gap at >= 0 s and nothing tighter
  is claimed.
- First-try (F4) rests on counted negatives in-clone plus a brief negative;
  the hub FIX-note stream is unpublished here, so a FIX that left no commit
  would be invisible to this audit — stated, not smoothed.
- The trio reading (F5) is n=3 inside one drain of n=12 commits / 11 stated
  pairs; the 3 s total spread is measured, but generalising "fill-local
  latency constant" beyond fill4b needs the next drain's fills, which rule 1's
  export would make a readout.
- The probe anomaly (F7) assumes the brief's probe seconds are exact as
  stated; if either probe second is itself minute-rounded on the hub, the
  -48 s / +97 s legs degrade to bounds — the ordering (probe 1 before this
  flip) survives any rounding under 48 s, and does not survive a larger one.
- Other-open-row states (BURST 404-mirror claims, git26 rc0 stall-cut, scoped
  landed >=997, open >=50 target) are brief tier B at the 22:16:43Z probe.

## FILES

studies/git37-wave231-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave231-landing-1212.md`
  — red first (exit 2, no file, this run); green count carried on the READY
  note below (floor >= 5); re-measured after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave231-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Subject-artefact re-runs (detail in F6): brief CHECK and freshness on
  `studies/git37-wave206-landing-1212.md` at HEAD `ba8c4b8`, values in F6 —
  the numbers-vs-prose grade.
- Full suite: `python3 -m pytest -q` — last line carried on the RESULT line.
  The count is invariant to this file: the baseline run at this HEAD before
  this row's first edit returned `5093 passed, 4 skipped, 312 xfailed`, and
  every run after it must return identical counts or the difference is named.
- `git status --porcelain` — shows only this studies file added by this row
  plus the pre-existing unstaged harness `opencode.json` edit, never staged;
  every commit this row makes touches this one studies file only
  (`git show --stat`, per commit).

## READY

READY: branch `burst/t_2612122219425b626d`; evidence commit: the first commit
that adds this file — its sha is recorded on the row note at READY time, never
inside this file (this seat's standing form, subject artefact :553-560). One
new file: `studies/git37-wave231-landing-1212.md`.

CHECK output (measured 2026-12-13, re-run after this restatement): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave231-landing-1212.md`
= 39 (exit 0, floor >= 5, re-measured after this restatement); freshness
`python3 tools/study_freshness_check.py studies/git37-wave231-landing-1212.md`
= exit 0, `dated=14 oldest=2026-12-12 reference=2026-12-13`; full suite
`python3 -m pytest -q` counts: `5093 passed, 4 skipped, 312 xfailed` (exit 0;
checker sub-agent run and author baseline at HEAD `ba8c4b8` identical in
counts, durations and warning lines run-variable). `git status --porcelain` then shows only this studies file
added by this row plus the pre-existing unstaged harness `opencode.json`
edit, never staged; every commit this row made touches this one studies file
only.
