# git37 wave252 landing 2026-12-13: seat git37's fill20b row t_261213021037e23718 closes to a MEASURED READY->LANDED of 879 s (692 s queue + 187 s sweep), 4th of 15 on the commit and done clocks (11th of 14 on total at position 4 of 14 pooled READY rows, median 838 s), inside the 02:43:41Z-02:44:22Z sweep (15 seats, tier B), its landed artefact (`f18e120`, the wave249 study) reproducing its named CHECK numbers verbatim at this HEAD and recomputing 5 of 5 printed weighted scores exactly — while its claim/pulse leg, its separate SEEN second, and git43's brief-relayed READY second all stay unresolved, the last by 2426 s before its own filing decode

Study date: 2026-12-13 · Seat: git37 · Subject row: `t_261213021037e23718`
(SL-GOAL fill20b, cycle249 replacements — this seat's own just-landed row, hub
done 2026-12-13T02:43:53Z, landed as commit `f18e120`) · This row:
`t_26121302523735ff0f` (SL-GOAL fill15, cycle252 replacements, filed
2026-12-13T02:52:37Z decoded).

FILES: studies/git37-wave252-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git37-wave252-landing-1212.md` was absent in this worktree (`ls`
  exit 2) and `git log --all --oneline -- studies/git37-wave252-landing-1212.md`
  returned 0 lines, so no sibling row landed this file first. This seat does
  not stand down.
- Brief CHECK red first (2026-12-13, before this write):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave252-landing-1212.md`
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

- Subject row filed 2026-12-13T02:10:37Z (row-id decode, tier D).
- Subject SEEN+READY at 2026-12-13T02:29:14Z (tier B, this brief);
  landed commit committer 2026-12-13T02:40:46Z (tier M, `f18e120`:
  `2026-12-12T21:40:46-05:00`); hub LANDED flip 2026-12-13T02:43:53Z (tier B).
- Sweep (tier B, this brief): the fifteen allocated seats' done flips run
  02:43:41Z-02:44:22Z (41 s span). Their landed commits run
  02:40:26Z-02:41:29Z (63 s span, tier M, this run); the fourteen rows with
  plausible brief-carried READY seconds (git43 excluded, F8) READY'd
  02:27:17Z-02:32:09Z (292 s span, tier B).
- Leader probes (tier B, this brief): 02:47:23Z and 02:49:52Z, OPEN=0 on the
  identical zero-set on each probe. Both probes follow this subject's flip
  (by 210 s and 359 s, F7).
- Clone HEAD freeze: `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer
  2026-12-13T02:41:29Z (git, tier M) — 43 s after the subject commit and
  144 s *before* the subject's hub done flip, so this freeze proves the
  commit existed in-clone and cannot prove hub timing (F8). Audit run
  2026-12-13 starting 03:04:10Z (`date -u`, this run); baseline full suite
  at this HEAD before the first edit returned the counts carried in S9.
- This row filed 2026-12-13T02:52:37Z (decode, tier D) — 524 s after the
  subject's LANDED flip, which is why this study exists.
- Brief context at cycle252 (tier B, quoted not re-measured): BURST rows
  claimed/todo on 404-mirror (fill20b/fill3g/fill22 briefs); scoped landed
  >=1140 (cycle252); restore target open >=50 and every-seat >=1.

## STUDY note (5 parts, FIRST-GO, before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt`, FIRST-GO line, this checkout)
names `tools/test_study_door.py` as this note's check; that path does not
exist here (`tools/` holds only `study_freshness_check.py` this run), so per
this seat's standing precedent (`studies/git37-wave249-landing-1212.md:57-63`)
the note ships inside the deliverable. It is not claimed that the named
door test passes.

- **ASKS:** fill15 git37 allocation: audit this seat's own just-landed row
  `t_261213021037e23718` (hub done 2026-12-13T02:43:53Z; SEEN+READY
  02:29:14Z) from hub row/note evidence to dated sources plus one ranked
  conclusion: its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try vs FIX-rounds, then >=5 dated sources and a ranked fleet
  lesson (first = do first). One new file, this slug; nothing else changes.
- **BEST:** extend this seat's own wave249 method rather than importing a
  sibling's form: verify the landing five ways from git, keep the two clocks
  apart, recompute every derived leg and the subject artefact's own printed
  scores from labelled inputs, then re-run the subject artefact's named
  CHECK commands at the current HEAD and grade its numbers separately from
  its prose — the exact re-run test the wave249 artefact applied to its
  predecessor and its own rank-2 rule demanded. New this cut: validate every
  brief-relayed READY second against the row's filing decode before pooling
  it (READY >= filed), because this brief's git43 relay fails that test by
  2426 s and matches git43's prior subject row verbatim (F8); the cohort is
  therefore stated pooled at n=14 with git43 flagged, never pooled at n=15
  on an impossible second. No new tool.
- **DATA:** measured this run at HEAD `fead2d0` (committer 02:41:29Z on
  2026-12-13). Subject commit
  `f18e120ab1921e6f1f9c33abc78b1b0a86d52ff3` (committer 02:40:46Z), parent
  `cab2a42` (git39-wave249, measured), child `01da13f` (git43-wave249, its
  parent measured as `f18e120`), one file
  `studies/git37-wave249-landing-1212.md` +453/-0, blob
  `dc8c5d55eb6eb30dd7f15dad6d11aa7c580b37f6` identical at the commit, at
  `main` and at HEAD, empty diff to HEAD (0 bytes), ancestor of HEAD
  (exit 0), exactly one `--all --grep` hit and one path commit for the
  subject row, no `*021037*` ref surviving. The fifteen brief-carried rows'
  commits located by row-id grep this run: span 02:40:26Z-02:41:29Z,
  subject at position 4 of 15. Subject artefact CHECK re-run at HEAD:
  `studies/git37-wave249-landing-1212.md` greps 37 date lines and freshens
  exit 0 with `dated=11 oldest=2026-12-12 reference=2026-12-13` — both
  verbatim against its in-blob READY line; its five printed weighted scores
  recompute 5/5 exact at weights 0.40/0.30/0.30 (this run); baseline suite
  at this HEAD before any edit: `5093 passed, 4 skipped, 312 xfailed`.
  Hub seconds come from this brief only — `notes_of` drops note `at`
  (`burst/supervisor.py:102`) — so every hub second is tier B. Row-id decode
  method: `tests/test_fill23_claim_to_land_1210.py:147` (Filing definition,
  read this run).
- **PLAN:** (1) stand-down + brief CHECK red; (2) five-way identity of
  `f18e120` plus parent/child position and the fifteen-row cohort replay
  with the READY>=filed validation; (3) evidence table grading each chain
  leg, with NIC stated where the brief is silent (claim/pulse, separate
  SEEN, READY sha); (4) legs on labelled inputs (stdlib datetime, this
  run) and the cohort table at n=14 pooled + git43 flagged; (5) re-run the
  subject artefact's CHECK numbers and recompute its printed weighted
  scores at this HEAD; (6) findings, scored ranked conclusion with a named
  winner, dated sources, Risks, CHECK + freshness + full suite; (7) reader
  + checker sub-agents for read-back and the run.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave252-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and NIC cells named, LANDED second 02:43:53Z (B) with
  landing sha `f18e120…` identified five ways (M); READY->LANDED stated as
  the measured 879 s (B,M,B) decomposed 692 s + 187 s; first-try graded on
  counted evidence; subject artefact CHECK numbers re-run and graded
  numbers-vs-prose including its printed weighted scores; relayed READY
  seconds validated READY>=filed before pooling (git43 excluded, stated);
  >=5 dated sources inside thresholds (freshness exit 0); ranked conclusion
  winner first; n=14 pooled limit stated, never pooled to fifteen; every
  commit this row makes touches this one studies file only and
  `git status --porcelain` then shows nothing but the pre-existing harness
  `opencode.json` edit, never staged; full suite green with its count on
  the RESULT line.

## Question

The subject row is this seat's own fill20b row, filed 2026-12-13T02:10:37Z (D),
SEEN+READY 2026-12-13T02:29:14Z (B), committed 02:40:46Z (M) at position 4 of
15 in the sweep batch, flipped done 02:43:53Z (B) inside the 02:43:41Z-
02:44:22Z sweep. What is its honest note chain, what is its READY->LANDED,
was it first-try, does the artefact it landed survive the re-run test its own
text prescribes — and what does a 692 s queue against a 187 s sweep, plus one
impossible relayed READY second in the same brief, say about reading this
drain?

Answer, up front: the landing is on main, verified five ways (F1); the chain
is complete from SEEN+READY onward but its claim/pulse leg and its separate
SEEN second are NIC for this seat in this brief (F2); **READY->LANDED is a
measured 879 s, decomposing as 692 s READY->commit queue plus a 187 s
commit->note sweep**, so a commit->note-only budget understates this row's
wait 4.7x (F3); **first-try** on counted evidence (F4); across the fourteen
pooled rows the READY, commit and done orders are identical (91 of 91 pairs),
while git37's total ranks 11th of 14, so totals track batch position, not
seats (F5); the subject artefact's CHECK numbers reproduce verbatim at this
HEAD (grep, freshness and suite counts identical) and all five of its
printed weighted scores recompute exactly (F6); both leader probes follow
this flip (+210 s, +359 s) (F7); and this brief's git43 READY relay
(01:30:19Z) precedes that row's filing decode (02:10:45Z) by 2426 s and
matches git43's prior subject row verbatim, so it is excluded from every
pooled band here (F8).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `fead2d0`,
freeze 02:41:29Z on 2026-12-13), **B** (brief-relayed: this row's fill15
brief; the hub board is not in this clone), **D** (derived: row-id
first-12-digits YYMMDDHHMMSS UTC decode per
`tests/test_fill23_claim_to_land_1210.py:147`, or stdlib `datetime`
subtraction on labelled inputs, computed this run), **B-text** (quoted by a
file inside this clone) or **NIC** (searched for, not found; never
interpolated). Two clocks are kept apart: `commit_at` (committer UTC, M)
and `note_at` (hub note, B). Landing identity is tested five ways:
`--all --grep` hit count, `git show` stat, parent/child chain,
`merge-base --is-ancestor`, and blob equality commit vs HEAD. Every
brief-relayed READY second is validated READY >= filed (D) before pooling;
a relay that fails is flagged, never pooled (F8).

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261213021037e23718` (digits `261213021037`) | 2026-12-13T02:10:37Z | D (decode) | Filing clock; also the wave249 study's own row (B-text, subject artefact header) | Claim time or claimant |
| 2 | Claim / BURST-404 / BRIEF-MIRROR / pulse flip to todo | **not stated for this seat in this brief** (allocation line states only SEEN+READY; BURST 404-mirror rows named are other seats') | NIC | Only that the row was todo by row 3 | Any split of the 1117 s filed->READY leg into queue vs work |
| 3 | SEEN note (`SEEN: pytest on the branch: …`, produced at `burst/supervisor.py:537`) | not separated from READY; brief states one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 02:29:14Z | The SEEN's own second |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present, 5-part (`studies/git37-wave249-landing-1212.md:57-125`) | B-text (in blob) | The landed attempt carried the FIRST-GO note | That the kit's named door test ran — `tools/test_study_door.py` absent (this run) |
| 5 | READY note (at/by/sha) | **at 2026-12-13T02:29:14Z** (B); by the git37 seat; branch `burst/t_261213021037e23718`; READY-named sha **not carried in the artefact by design** (subject artefact READY section: sha recorded on the row note, never inside the file) | B (at) / NIC (sha) | The row self-flagged READY 692 s before its landed commit | The pre-squash branch tip it named |
| 6 | FIX round(s) after READY | none named in this brief for git37; exactly one `--all --grep` hit and one path commit in the clone (M) | B negative / M negative | No hold condition fired at the 02:41:29Z freeze | A hub-side FIX stream — unpublished in this clone; see F4 |
| 7 | Landed commit naming seat git37 + row id | **`f18e120ab1921e6f1f9c33abc78b1b0a86d52ff3`**, committer 2026-12-13T02:40:46Z, parent `cab2a42…` (git39-wave249), child `01da13f…` (git43-wave249, parent = this sha, committer 02:41:00Z, 14 s later), cohort position 4 of 15, one file +453/-0 | M | This batch's landing commit for this row exists in the clone; position pinned by the parent/child chain and the fifteen-row replay, not by clock proximity | Any note-leg second |
| 8 | Squash equivalence | blob `dc8c5d55eb6eb30dd7f15dad6d11aa7c580b37f6` identical at `f18e120:`, at `main:` and at `HEAD:`; diff to HEAD 0 bytes; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed | That no later row re-touched the file (one path commit, row 6) |
| 9 | Pre-land seat branch | no `*021037*` ref survives (`for-each-ref`, this run) | M (absence) | The seat branch was pruned after the squash | The pre-squash tip — NIC, and by the artefact's own handoff design unrecoverable from the blob |
| 10 | Hub LANDED flip | 2026-12-13T02:43:53Z | B (brief) | Position on the hub clock; commit->note 187 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha/at | hub-side note not in clone; the commit it recorded is `f18e120…` | NIC (note) / M (commit) | The sha a LANDED note for this row must have recorded is pinned five ways | The note's own text |
| 12 | Landing-time suite for the subject | in-blob `5093 passed, 4 skipped, 312 xfailed` (subject artefact READY section, its HEAD `5134f49`); baseline re-run at HEAD `fead2d0` this run: `5093 passed, 4 skipped, 312 xfailed` (S9) | B-text / M (re-run) | The row landed green at its freeze, and identical counts reproduce at this HEAD (F6) | A count at any other commit |
| 13 | Leader OPEN=0 probes | 02:47:23Z (210 s **after** this flip) and 02:49:52Z (359 s after) | B | The seat was zeroed by the sweep; both probes can observe this row's flip (F7) | The probes' scope beyond the fifteen listed seats |
| 14 | Audit freeze for this study | HEAD `fead2d0` committer 2026-12-13T02:41:29Z; audit run from 03:04:10Z | M | The state every M cell above was read at; note the freeze committer precedes the hub flip by 144 s (F8) | Hub timing of the flip itself |

Read strictly: rows 7-8 are the strongest facts (M). Row 2 is again the
weakest cell in this seat's chain — this brief states pulse seconds for no
seat in the git37 allocation line, so the 1117 s filed->READY leg cannot be
split for this row (F2, rule 1 below).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 3/5) | 1117 s (18m37s) | D -> hub note (B) | D; claim + pulse + work inseparable (row 2 NIC) — 56.0% of filed->LANDED |
| SEEN+READY -> landed commit (5 -> 7) | **692 s (11m32s)** | hub note (B) -> committer (M) | D; lander queue until the batched landing |
| landed commit -> LANDED note (7 -> 10) | **187 s (3m07s)** | committer (M) -> hub note (B) | D; the sweep leg at cohort position 4 of 15 |
| **READY -> LANDED (total, 5 -> 10)** | **879 s (14m39s)** | hub note (B) -> hub note (B) | **measured** — both seconds stated in the brief, commit between them (M) |
| filed -> landed commit (1 -> 7) | 1809 s (30m09s) | D -> committer (M) | D |
| filed -> LANDED note (1 -> 10) | 1996 s (33m16s) | D -> hub note (B) | D; a total, not a work time |
| LANDED note -> probe 02:47:23Z (10 -> 13) | 210 s | hub note (B) -> hub probe (B) | D; exact, probe second stated |
| LANDED note -> probe 02:49:52Z | 359 s | hub note (B) -> hub probe (B) | D; exact |
| LANDED note -> this row filed (10 -> refill) | 524 s | hub note (B) -> D | D; seat-zero -> refill reaction for the wave252 cycle |
| landed commit -> clone HEAD committer (02:41:29Z) | 43 s | committer (M) -> committer (M) | M-derived; the commit was in-clone within 43 s of its committer second — a ceiling on commit mirror lag, nothing hub-side |

## The sweep cohort at n=14 pooled + git43 flagged — one batch, orders identical (M commits; hub seconds B)

This brief carries SEEN+READY and done seconds for the fifteen allocated
seats (git31, git32, git34, git36, git37, git38, git39, git40, git41, git43,
git44, git45, git46, git47, git48). Fourteen READY seconds pass the
READY>=filed validation; git43's does not (01:30:19Z relayed vs 02:10:45Z
filed decode, -2426 s, F8) and is excluded from every pooled band below.
Computed this run on the brief seconds and the measured commits:

1. **All three orders identical, 14/14.** READY order = commit order =
   done order for the fourteen pooled rows (91 of 91 pairs concordant on
   every clock pair, this run, no ties). git37 sits 4th on every clock.
   git43's commit (02:41:00Z) and done (02:43:55Z) also sit at position 5
   on their clocks — only its relayed READY second is stale.
2. **The sweep leg is nearly constant; totals inherit READY spacing.**
   Queue (READY->commit) at n=14 runs 560-789 s (229 s spread, median
   665.5 s); sweep (commit->note) runs 172-195 s (23 s band, median 173 s);
   totals run 733-984 s (median 838 s). git37: queue 692 s, sweep 187 s,
   total 879 s — 11th of 14 on total, 41 s above the median, inside a
   batch whose commits span 63 s and flips span 41 s. Nothing
   seat-specific is needed: in a batch like this, totals are READY-second
   spacing (292 s from first pooled READY 02:27:17Z to last 02:32:09Z)
   read through a near-constant sweep.
3. **Contrast with the predecessor wave, stated not pooled.** Wave249's
   nine-row batch showed sweep 205-275 s and a sweep-only understatement
   of 8.4x for its subject; this fifteen-seat sweep's sweep leg is
   172-195 s and the understatement for this row is 4.7x (879/187). The
   queue share falls from 88.1% (wave249 subject) to 78.7% here — still
   the dominant term, still invisible to a commit->note-only reading.

Per-row queue/sweep/total (s, computed this run; READY and done tier B,
commit tier M), ordered by READY, pooled n=14:

| Seat | READY | Commit | Done | Queue | Sweep | Total |
|---|---|---|---|---|---|---|
| git32 | 02:27:17Z | 02:40:26Z | 02:43:41Z | 789 | 195 | 984 |
| git40 | 02:27:39Z | 02:40:32Z | 02:43:45Z | 773 | 193 | 966 |
| git39 | 02:28:06Z | 02:40:37Z | 02:43:50Z | 751 | 193 | 944 |
| **git37** | **02:29:14Z** | **02:40:46Z** | **02:43:53Z** | **692** | **187** | **879** |
| git31 | 02:29:48Z | 02:41:06Z | 02:43:58Z | 678 | 172 | 850 |
| git41 | 02:30:02Z | 02:41:09Z | 02:44:01Z | 667 | 172 | 839 |
| git47 | 02:30:03Z | 02:41:11Z | 02:44:04Z | 668 | 173 | 841 |
| git38 | 02:30:09Z | 02:41:13Z | 02:44:06Z | 664 | 173 | 837 |
| git44 | 02:30:30Z | 02:41:17Z | 02:44:09Z | 647 | 172 | 819 |
| git45 | 02:30:37Z | 02:41:19Z | 02:44:11Z | 642 | 172 | 814 |
| git36 | 02:30:55Z | 02:41:21Z | 02:44:14Z | 626 | 173 | 799 |
| git48 | 02:31:08Z | 02:41:23Z | 02:44:16Z | 615 | 173 | 788 |
| git46 | 02:31:29Z | 02:41:27Z | 02:44:20Z | 598 | 173 | 771 |
| git34 | 02:32:09Z | 02:41:29Z | 02:44:22Z | 560 | 173 | 733 |

Flagged, not pooled: git43 — READY relayed 01:30:19Z (B, fails
READY>=filed by 2426 s, F8), commit 02:41:00Z (M, `01da13f`), done
02:43:55Z (B). As-stated queue/sweep/total would read 4241/175/4416 s; the
sweep 175 s sits inside the cohort band, which is how the stale relay is
detected as a READY-side carry-over rather than a slow landing.

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_261213021037e23718` returns exactly one commit (this
run, HEAD `fead2d0`); `git show` gives one file,
`studies/git37-wave249-landing-1212.md` +453/-0, parent `cab2a42` (git39's
wave249 commit); `git show` on the child `01da13f` names `f18e120…` as its
parent (its committer 02:41:00Z, 14 s after the subject's), and the
fifteen-row replay pins cohort position 4 of 15 from the object graph;
`merge-base --is-ancestor f18e120 HEAD` exits 0, as does ancestry from
`main`; blob `dc8c5d55…` is identical at the landed sha, at `main` and at
HEAD with an empty diff. PASS-ID, not PARTIAL-NOTE. Mirror note: the commit
was in this clone by the HEAD committer freeze 02:41:29Z, <= 43 s after its
committer second — a ceiling on commit mirror lag only (F8).

F2. **The chain is complete from SEEN+READY onward; exactly two time legs
stay NIC, and both are this seat's cells.** (a) The claim/pulse second: this
brief states no claim or pulse second for git37, so the 1117 s
filed->READY leg is an undifferentiated queue-plus-work total. (b) The
separate SEEN second: the brief states one combined `SEEN+READY` second for
every seat, so the SEEN the supervisor posts at `burst/supervisor.py:537`
immediately before its READY at :538 has no own second anywhere. Every other
time leg is stamped: filed (D), SEEN+READY (B), commit (M), LANDED (B). The
READY-named sha additionally stays NIC by the artefact's own handoff design
(row 5). Same two NIC cells as the predecessor audit — the gap is standing,
not one brief's omission.

F3. **READY->LANDED is a measured 879 s; the queue is 78.7% of it.** 692 s
READY->commit + 187 s commit->LANDED note = 879 s, no interior NIC leg.
Across the fourteen pooled pairs (this run): queue term [560 s, 789 s],
sweep [172 s, 195 s] — a 23 s band against the queue's 229 s spread —
total [733 s, 984 s], median 838 s. A budget built on commit->note alone
understates this row's wait 4.7x (879/187 = 4.70) and the cohort's first
row's wait 5.0x (984/195). The sweep leg at n=14 is nearly constant
(median 173 s, and 172-173 s for every row from position 5 on), so a
sweep-only reading measures batch position in the lander window, never
the wait before it.

F4. **First-try, evidenced on counted negatives.** One mainline commit names
the row id (M); one commit touches the artefact path (M); no surviving
`burst/t_261213021037e23718` ref and no salvage commit (M absence); the brief
names no FIX round for git37 — its allocation line carries a single
SEEN+READY second (B negative for this seat); the artefact carries one
STUDY note and no FIX round of its own (B-text); its in-blob suite line
records green at landing (row 12). Stated limit, as the subject artefact
stated its own: the hub FIX-note stream is unpublished in this clone, so "no
FIX was ever posted" is stronger than this file claims — what is counted is
that no FIX left a second commit, a salvage, or a named hold for this seat.

F5. **In a batched landing, totals track batch position, not seats.** The
table above: READY order = commit order = done order, 91 of 91 pairs
concordant at n=14, no ties. git37 — 4th to READY, 4th to commit, 4th to
done — has the 11th-shortest total (879 s) because its queue (692 s) is
the batch's middle, not because anything seat-specific ran slow or fast:
its READY second sits 68 s after git39's and 34 s before git31's, and its
total sits 65 s below git39's 944 s and 29 s above git31's 850 s on
exactly that spacing. The honest unit of comparison is the batch
position, never the seat, on a single wave.

F6. **The subject artefact's CHECK numbers reproduce verbatim, and its
printed scores are clean again.** Re-run at HEAD `fead2d0` this run:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git37-wave249-landing-1212.md` = 37 date lines — exactly the value
its READY section recorded. The freshness tool on it exits 0 and prints the
identical summary it quoted (`dated=11 oldest=2026-12-12
reference=2026-12-13`). Recomputing its five printed weighted scores from
its printed inputs at weights 0.40/0.30/0.30 (subject artefact ranked
table), this run: 4.70 / 4.60 / 4.40 / 4.30 / 4.00 all recompute exactly.
The baseline suite at this HEAD returns `5093 passed, 4 skipped, 312
xfailed`, identical counts to its in-blob line at its own HEAD (row 12).
Grade: CHECK output 2 of 2 reproduced verbatim, printed scores 5 of 5
exact.

F7. **Both probes follow this flip.** 02:47:23Z is 210 s after the
02:43:53Z flip and 02:49:52Z is 359 s after it, so either probe can be this
sweep's observation probe, and the two probes' identical OPEN=0 result on
the same fifteen-seat zero-set is a consistent double observation, not a
race against the sweep. Scope limit: the brief states the zero-set as the
fifteen allocated seats; open counts beyond them are not re-measured here.

F8. **Two brief-relay flaws this cut caught by validation, stated plainly.**
(a) git43's allocation line relays `SEEN+READY in todo 01:30:19Z sha
ad308ecca962` — a second that precedes git43's own filing decode
(02:10:45Z, row `t_261213021045df6eb3`) by 2426 s. That exact string is
git43's *prior* subject row's relay (`studies/git43-wave249-landing-1212.md`
lines 23-24, for row `t_261213001119361d65` [fill5e], READY 01:30:19Z sha
`ad308ecca962`): a carry-over from the previous cycle's allocation, not
this row's READY. Pooled naively it would inject a phantom 4416 s total
into the cohort median; flagged and excluded, the bands in F3/F5 stand.
Its commit/done seconds (02:41:00Z / 02:43:55Z, positions 5 of 15) are
unaffected and consistent. (b) This clone's HEAD committer (02:41:29Z)
*precedes* the hub done flips (02:43:41Z-02:44:22Z) by 132-173 s: the
commits landed in git before the hub flipped the rows, so no M cell in
this file can bound hub-clock lag — the 43 s commit->HEAD leg bounds git
mirror lag only. Neither flaw touches this seat's own chain cells (F1-F7);
both are exactly what rule 1's validated export would prevent.

F9. **Other open rows at freeze, cited honestly.** BURST rows claimed/todo
on 404-mirror, scoped landed >=1140 (cycle252), and the restore target
open >=50 / every-seat >=1 are brief tier B and are not re-measured here.
This row's own brief is readable, so no BRIEF-MIRROR wait applies to this
seat.

## Ranked conclusion (first = do first)

Weights inherited unchanged from this seat's wave249 audit so scores stay
comparable across the seat's line (`studies/git37-wave249-landing-1212.md`
ranked table): comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt
today), measurability 0.30. Scores 1-5, justified by F1-F9 — with every
weighted cell recomputed from its printed inputs this run (the F6 lesson
applied to this table itself).

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Export per-row clock seconds at landing — claim/pulse, SEEN and READY as separate fields, not one combined second — validated at emission (filed <= claim <= SEEN <= READY <= landed)** — in the landing pass (`superleader/landing_process.py` `RowResult` :347 carries row/branch/sha but no timestamp, re-read this run) with a test asserting the fields emit per row and a stale second fails red naming the field. This cut proves the payoff and the failure mode both persist: with READY, commit and LANDED seconds stated, F3/F5 are arithmetic across the batch; the two time cells still NIC for this seat (F2) are exactly a missing pulse second and the combined SEEN+READY second, and git43's relay shows an unvalidated carried-over second is not merely missing but actively wrong (F8) | 5 | 4 | 5 | **4.70** |
| 2 | **Re-run a landed artefact's named CHECK commands at the audit HEAD and recompute its printed scores, grading numbers separately from prose** — re-applied here: grep 37 and the identical freshness summary reproduce verbatim at HEAD `fead2d0` (F6), and recomputing the subject's five weighted cells confirms 5/5 exact. Cheap, no code change, and the only test that separates a measured artefact from a placeholder one | 4 | 5 | 5 | **4.60** |
| 3 | **Budget READY->LANDED as queue + sweep, publish batch position beside any per-seat figure, and never quote a sweep-only latency** — measured here 692 s + 187 s = 879 s (F3); cohort-wide at n=14 the queue holds [560 s, 789 s] and the sweep [172 s, 195 s], orders identical 91/91 (F5). A commit->note-only SLA understates this row 4.7x, and git37's 11th-of-14 total is pure position spacing. Depends on rule 1's export for per-row queue terms beyond brief-carried seconds, hence ranked below it | 5 | 4 | 4 | **4.40** |
| 4 | **Validate every brief-relayed READY second against the row-id filing decode (READY >= filed) before pooling it into any cohort band** — executable today with no code change: this brief's git43 relay fails by 2426 s and is verbatim its prior subject row's relay (F8); pooled, it would have moved the cohort median off a phantom 4416 s total. One decode per row, stated exclusions, never a silent pool | 4 | 5 | 4 | **4.30** |
| 5 | **Verify the landed sha five ways before writing any chain cell** — grep count, stat, parent/child, ancestor, blob equality (F1). The READY-named pre-squash sha stays NIC by this seat's own artefact design (row 5), so identity rests on the object graph | 4 | 5 | 3 | **4.00** |

**Winner: rule 1, executed first.** Rules 2-5 are all executable today on
brief-carried seconds and are ordered behind it only because rule 1 is what
makes them readouts instead of replays on the next drain — and because this
cut caught a relayed second that was not just missing but stale (F8), which
only emission-time validation stops at the source. First executable step
(no code in this study row, which may touch only its one studies file):
extend `RowResult` emission in the landing pass with `claim_at`, `seen_at`,
`ready_at`, `landed_sha`, `landed_at` per row and assert
`filed_at <= claim_at <= seen_at <= ready_at <= landed_at`; its test feeds a
two-row queue with a combined SEEN+READY note and a carried-over READY
second and asserts emission fails red naming the offending field. Check:
`python3 -m pytest -q` (full suite) plus the new test file's own run.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill15 brief (git37 allocation: subject row done at 02:43:53Z; SEEN+READY 02:29:14Z; fifteen allocations with READY/done seconds and landed shas for git31/git32/git39/git40/git43; sweep done span 02:43:41Z-02:44:22Z over fifteen seats; probes 02:47:23Z and 02:49:52Z OPEN=0; BURST rows on 404-mirror; scoped landed >=1140 cycle252) | 2026-12-13 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `fead2d0` (committer freeze 02:41:29Z): five-way identity of `f18e120`, parent `cab2a42`, child `01da13f` naming `f18e120` as parent, blob equality at commit/main/HEAD, empty diff, ancestor checks, one-hit grep counts, no surviving `*021037*` ref, stand-down probes, UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed artefact `studies/git37-wave249-landing-1212.md` (commit `f18e120`, committer 02:40:46Z that day, +453/-0): STUDY note, evidence table, legs, ranked table and READY section carrying no self-sha by design; its CHECK numbers and printed scores re-graded in F6 | 2026-12-13 | tool (within 60d) |
| S4 | Subject's predecessor artefact `studies/git37-wave241-landing-1212.md` read at HEAD this run via the subject's citations: the seat-line method (five-way identity, two clocks, re-run-the-CHECK grading) this cut extends | 2026-12-13 | tool (within 60d) |
| S5 | Sweep cohort replay this run: the fifteen allocated rows' commits located by row-id grep at HEAD `fead2d0`, committer span 02:40:26Z-02:41:29Z, subject at position 4 of 15; per-row queue/sweep/total computed from S1 seconds against these commits; git43 READY relay validated against its filing decode and excluded (F8) | 2026-12-13 | measured (within 60d) |
| S6 | `burst/supervisor.py` lines 102, 537-538 (read at HEAD this run): `notes_of` drops note `at`; the SEEN note text posted immediately before the READY note form, only when the branch test count is zero | 2026-12-13 | tool (within 60d) |
| S7 | `superleader/landing_process.py` line 347 (read at HEAD this run): `RowResult` carries no timestamp, the gap rule 1 extends | 2026-12-13 | tool (within 60d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py` Filing definition at line 147 (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method used for every D filing clock in this file | 2026-12-12 | method (within 2y) |
| S9 | Baseline full-suite run at HEAD `fead2d0` before any edit this row made: `5093 passed, 4 skipped, 312 xfailed` (exit 0) — graded against the subject artefact's in-blob landing-time line in F6 | 2026-12-13 | measured (within 60d) |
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

- Every hub second is brief tier B; the 879 s is arithmetic on two stated
  seconds (02:29:14Z, 02:43:53Z) with the measured commit between them, not
  a hub replay. If a hub export disagrees with either, F3 and rules 1/3
  must be re-issued, not patched.
- Row 2 (claim/pulse) is NIC for this seat: the 1117 s filed->READY leg mixes
  queue wait, claim reaction and build with no carrier to split it, and the
  56.0% share in the legs table inherits that limit.
- The SEEN second is combined with READY (row 3): supervisor code order
  (`burst/supervisor.py:537-538`) posts SEEN immediately before READY, so the
  combined second bounds the SEEN-to-READY gap at >= 0 s and nothing tighter
  is claimed.
- First-try (F4) rests on counted negatives in-clone plus a brief negative;
  the hub FIX-note stream is unpublished here, so a FIX that left no commit
  would be invisible to this audit — stated, not smoothed.
- The cohort reading (F5) is n=14 pooled inside one sweep; git43's READY
  second is excluded as a stale carry-over (F8) on decode evidence, and no
  fifteen-row order or band claim is made — generalising "sweep stays in a
  ~25 s band" beyond this batch needs rule 1's export.
- The probe legs (F7) assume the brief's probe seconds are exact as stated;
  if either probe second is itself minute-rounded on the hub, the +210 s /
  +359 s legs degrade to bounds — the ordering (both probes after this flip)
  survives any rounding under 210 s, and does not survive a larger one.
- The clone HEAD committer precedes the hub flips (F8b), so git mirror lag
  for the *hub note* is unbounded by anything measured here; only the
  43 s commit mirror ceiling is claimed.
- Other-open-row states (BURST 404-mirror claims, scoped landed >=1140,
  open >=50 target) are brief tier B at cycle252.

## FILES

studies/git37-wave252-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave252-landing-1212.md`
  — red first (exit 2, no file, this run); green count carried on the READY
  note below (floor >= 5); re-measured after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave252-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Subject-artefact re-runs (detail in F6): brief CHECK and freshness on
  `studies/git37-wave249-landing-1212.md` at HEAD `fead2d0`, values in F6 —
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

READY: branch `burst/t_26121302523735ff0f`; evidence commit: the first commit
that adds this file — its sha is recorded on the row note at READY time, never
inside this file (this seat's standing form, subject artefact READY section). One
new file: `studies/git37-wave252-landing-1212.md`.

CHECK output (measured 2026-12-13, re-run after this restatement): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave252-landing-1212.md`
= 38 (exit 0, floor >= 5, re-measured after this restatement);
freshness
`python3 tools/study_freshness_check.py studies/git37-wave252-landing-1212.md`
= exit 0, `dated=11 oldest=2026-12-12 reference=2026-12-13`; full suite `python3 -m pytest -q` counts:
`5093 passed, 4 skipped, 312 xfailed` (baseline at HEAD `fead2d0` before any
edit; final run carried on the RESULT line). `git status --porcelain` then shows
only this studies file added by this row plus the pre-existing unstaged
harness `opencode.json` edit, never staged; every commit this row made touches
this one studies file only.
