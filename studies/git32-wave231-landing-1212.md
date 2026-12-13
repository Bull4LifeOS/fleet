# git32 wave231 landing 2026-12-12: the seat's own fill19 row t_2612121930202eb6b1 landed LAST of the 12-commit drain (`3d33a76`, 22:12:17Z / hub 22:15:21Z) yet paid the SHORTEST READY->LANDED of the eleven stated rows — measured 369 s = 185 s READY->commit + 184 s commit->note — because 9532 s (96.3%) of its 9901 s age was spent BEFORE READY; the lander queue is not this row's bottleneck, the unstamped claim/SEEN interval is

Slug: `git32-wave231-landing-1212` · Study date: 2026-12-12 · Seat: git32 ·
Subject row: `t_2612121930202eb6b1` (SL-GOAL study fill19, cycle216 replacements —
this seat's own just-landed row, hub done 2026-12-12T22:15:21Z, **last flip** of
the wave231 drain) · This row: `t_2612122219391ab039` (SL-GOAL fill11,
cycle231 replacements, filed 2026-12-12T22:19:39Z decoded).

FILES: studies/git32-wave231-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git32-wave231-landing-1212.md` was absent in this worktree
  (`ls` exit 2, this run) and `git log --all --oneline --
  studies/git32-wave231-landing-1212.md` returned 0 lines, so no sibling row
  landed this file first. `ls studies | grep wave231` at the probe showed the
  git13/git14/git19 wave231 studies only. This seat does not stand down.
- Brief CHECK red first (this run, before this write): `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave231-landing-1212.md` exits 2
  (no such file). The measured count on the READY note below is the green run.
- The subject's landing is clean: exactly one `--all --grep` hit for the
  subject row id (`3d33a76`, this run), one file in that commit, and this
  brief names no FIX round for any of the eleven seats it lists. The subject's
  landed artefact `studies/git32-wave216-landing-1212.md` carries its own
  READY paragraph in-blob (`:456-469`), so no brief-not-readable /
  BRIEF-MIRROR wait applies to this seat; the brief's BURST 404-mirror
  claimed-stuck rows (fill10/fill3d/fill13 briefs) and the git26 fill7 BURST
  rc0 stall-cut at 22:06:50Z are other rows, cited and not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration present before this row's first edit, never staged by
  this row (same exclusion as the seat's landed predecessors).

## Freezes (stated, never smoothed)

- Wave231 drain, git clock (tier M, this run): commits 22:10:42Z-22:12:17Z
  (95 s commit span), twelve commits, contiguous first-parent
  (`3a08b5a..3d33a76`, each commit's parent the previous row's commit).
- Wave231 drain, hub clock (tier B, this brief): hub done 22:14:44Z-22:15:21Z
  (37 s hub span), eleven allocated seats, git14 first at 22:14:44Z and the
  subject git32 last at 22:15:21Z.
- Leader recount after the wave (tier B): probes 22:14:18Z and 22:16:43Z,
  OPEN=0 on each of the eleven seats.
- Clone HEAD freeze: `ba8c4b8a621952bef9abf81da45791ba31f86dea`, committer
  2026-12-12T18:57:45-05:00 = 22:57:45Z (tier M); every M cell below was read
  at that HEAD. Audit freeze 2026-12-13T00:03:41Z (`date -u`, this run).
- My own row filed 2026-12-12T22:19:39Z (row-id decode, tier D) — after the
  subject's flip, which is why this study exists.
- Everything below is true only at its stated freeze. The brief's other
  open-row context (BURST 404-mirror rows; git26 fill7 stall-cut 22:06:50Z;
  scoped landed >=997 cycle231; restore target open >=50, every-seat >=1)
  is tier B at the 22:16:43Z probe, quoted and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`, this checkout) names
`tools/test_study_door.py` as this note's check; that path does not exist here
(`ls tools/` returns only `study_freshness_check.py`, this run), so per the
seat precedent (`studies/git32-wave216-landing-1212.md:52-105`) the note ships
inside the deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill11 git32 allocation: audit this seat's own just-landed row
  `t_2612121930202eb6b1` (hub done 2026-12-12T22:15:21Z) from hub row/note
  evidence to dated sources plus one ranked conclusion: its note chain
  (claim/BURST-404 -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated
  sources and a ranked fleet lesson (first = do first).
- **BEST:** Extend this seat's own audit chain instead of rebuilding the
  method. The subject's landed artefact `studies/git32-wave216-landing-1212.md`
  is the first link whose payload carries its own readiness legs (READY
  paragraph naming first-commit sha `223616355956` at 21:51:51Z, 462 lines,
  suite tail; `:458-469`) because its ranked lesson 1 prescribed exactly that
  form — so this cut can do what wave216 could only bound: with the brief
  stating both READY and LANDED seconds, READY->LANDED becomes a measured
  span, and the payload legs let the landing tail (+11 lines to the 473-line
  landed blob) be checked P-vs-M. The new question wave216 leaves open is
  where the 9532 s before READY went; the brief's combined `SEEN+READY`
  second does not separate claim wait from work interval, and `notes_of`
  still drops the event `at` (`burst/supervisor.py:101-106`, read this run).
- **DATA:** Measured this run at HEAD `ba8c4b8` (committer 22:57:45Z).
  Subject commit `3d33a76b52b616f0690d4c8bd16a95d92f69af31` (committer
  2026-12-12T22:12:17Z), parent `91db2a8` (git3, drain position 11 of 12), one
  file `studies/git32-wave216-landing-1212.md` +473/-0, blob
  `88e50ee8a8e039aa4ce90125f9e4b7faab5c56d1` identical at the sha and at HEAD,
  ancestor of HEAD (exit 0), exactly one `--all --grep` hit. No ref names the
  subject row branch (`git for-each-ref | grep -c 193020eb6b1` = 0) and its
  READY-named first-commit sha `223616355956` is not a valid object in this
  clone (`git cat-file -t` fatal, this run). Row-id decodes: first 12 digits
  as YYMMDDHHMMSS UTC (method `tests/test_fill23_claim_to_land_1210.py`).
  Hub seconds come from this brief only — tier B, never re-measured here.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) verify the landing
  five ways (grep count, stat, ancestor, blob-at-sha vs HEAD, parent);
  (3) grade the subject chain per leg with a tier per cell, using the landed
  payload's own READY legs as tier P; (4) compute the legs and the eleven-row
  stated cohort distribution in stdlib `datetime`; (5) findings, >=5 dated
  sources, ranked conclusion with the winner's first executable step;
  (6) brief CHECK + freshness + full suite via the checker sub-agent.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave231-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and LANDED sha `3d33a76` (M); READY->LANDED stated as
  the measured 369 s with both terms; cohort distribution over the eleven
  stated rows; >=5 dated sources inside thresholds (freshness exit 0);
  ranked conclusion winner first; committed diff lists only this studies
  file; full suite green with its count on the READY note.

## Question

The subject row is this seat's own fill19 row, READY at 2026-12-12T22:09:12Z
(brief, combined SEEN+READY) and flipped done at 2026-12-12T22:15:21Z (brief)
as the last flip of a twelve-commit drain whose git clock ran
22:10:42Z-22:12:17Z and whose hub clock ran 22:14:44Z-22:15:21Z. What is its
true note chain, what is its honest READY->LANDED, was it first-try, and
where did its 9901 s of age actually go?

Answer, up front: the landing is on main and verified five ways (F1); the
chain is complete at the ends and combined in the middle — filed 19:30:20Z,
seat branch created 20:46:36Z (P), SEEN+READY 22:09:12Z, commit 22:12:17Z,
LANDED 22:15:21Z, with the SEEN's own second NIC (F2); **READY->LANDED is a
measured 369 s (6m09s), the shortest of the eleven stated rows**, split
185 s READY->commit + 184 s commit->note, against git14's first-position
1100 s = 858 s + 242 s (F3); the row is **first-try** on the git clock (F4);
**96.3% of its age precedes READY** — 9532 s filed->READY against a
369 s landing leg, a 25.8x ratio (F5); and the payload-carried readiness
legs that wave216's lesson 1 prescribed are what make the +11-line landing
tail auditable at all (F6). The load-bearing gap is unchanged in kind since
wave216: the pre-READY interval is one combined second, so claim wait and
work interval cannot be told apart (F5, lesson 1).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `ba8c4b8`),
**B** (brief-relayed: this row's fill11 brief; the hub board is not in this
clone), **D** (derived: row-id decode, or stdlib `datetime` subtraction on
labelled inputs), **P** (quoted by the landed payload itself) or **NIC**
(searched for, not found; never interpolated). Two clocks are kept apart:
`commit_at` (committer UTC, M) and `note_at` (hub note, B). Landing
equivalence is tested five ways: `--all --grep` hit count, `git show` stat,
`merge-base --is-ancestor`, blob hash at the sha vs at HEAD, parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612121930202eb6b1` (id digits `261212193020`) | 2026-12-12T19:30:20Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Seat branch `burst/t_2612121930202eb6b1` created from origin/main | 2026-12-12T20:46:36Z | P (`studies/git32-wave216-landing-1212.md:27-29`, reflog epoch 1797108396) | The seat's worktree existed by then; filed->branch = 4576 s (D) | That branch creation is the claim event — the brief does not say so |
| 3 | SEEN note (pytest line, posted by the push path) | not separated from READY in this brief; one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 22:09:12Z; the push path posts `SEEN:` then `READY` itself (`burst/supervisor.py:536-538`, read this run) | The SEEN's own second, hence claim-wait vs work split |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git32-wave216-landing-1212.md:52-105`) | P (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the kit's named door test ran — `tools/test_study_door.py` is absent here |
| 5 | READY note (at/by/sha) | **at 2026-12-12T22:09:12Z** (B); by the git32 seat; the push path reads the sha live (`git rev-parse HEAD`, `burst/supervisor.py:535`); in-payload legs name first commit `223616355956` at 21:51:51Z, 462 lines, suite tail `5093 passed, 4 skipped, 312 xfailed` | B (at) / P (legs; `studies/git32-wave216-landing-1212.md:458-469`) | The row self-flagged READY with a named branch sha, 185 s before its landed commit; first-commit legs precede READY by 1041 s (D) | Byte-equality against the dead branch — `223616355956` is not a valid object in this clone (M, this run) |
| 6 | FIX round(s) after READY (K05) | none named in this brief for this row; no second commit for the row id in the clone | B negative / M negative | No hold condition fired for this row at the 2026-12-13T00:03:41Z freeze | A first-try PASS by itself — see F4 for the full evidence set |
| 7 | Landed commit naming seat git32 + row id | **`3d33a76b52b616f0690d4c8bd16a95d92f69af31`**, exactly one `--all --grep` hit, committer 2026-12-12T22:12:17Z, parent `91db2a8`, drain position 12 of 12, one file `studies/git32-wave216-landing-1212.md` +473/-0 | M | This drain's landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `88e50ee8a8e039aa4ce90125f9e4b7faab5c56d1` identical at `3d33a76:studies/git32-wave216-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — PASS-ID | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | Pre-land seat branch | branch `burst/t_2612121930202eb6b1` gone (0 refs match the row id, this run); READY-named first-commit sha unreachable | M (absence) | The seat branch was pruned after the squash | The pre-squash tip commit — NIC |
| 10 | Hub LANDED flip | 2026-12-12T22:15:21Z — **last flip** of the drain (git14 first at 22:14:44Z) | B (brief) | Position on the hub clock; commit->note 184 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `3d33a76` | NIC (note) / M (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed` (exit 0), recorded in the landed file's own legs and CHECK output (`studies/git32-wave216-landing-1212.md:444-447`) | P (in blob) | The row landed green; a pre-land FIX round would have shown as a second commit or a hold — none exist | A count at an arbitrary later commit |
| 13 | Leader OPEN=0 probes | 22:14:18Z and 22:16:43Z (both stated as seconds) | B | The seat was zeroed by this wave, hence this fill11 study exists | The probes' scope, or any claim/READY second beyond row 5 |
| 14 | Audit freeze for this study | HEAD `ba8c4b8` committer 22:57:45Z; audit freeze 2026-12-13T00:03:41Z | M | The state every M cell above was read at | Any hub-side state after 22:15:21Z |

Read strictly: rows 7-8 are the strongest facts (M). Row 5's legs are tier P —
the payload quoting itself — which is precisely the wave216 lesson-1 form:
they survive the branch prune (row 9) because they ride inside the landed
blob. Row 3 is the weak leg: one combined second for two distinct notes the
push path posts separately (`burst/supervisor.py:536-538`).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> seat branch created (1 -> 2) | 4576 s (1h16m16s) | D -> P | D; pickup latency if branch creation marks seat start — unproven, see F5 |
| seat branch -> SEEN+READY (2 -> 5) | 4956 s (1h22m36s) | P -> B | D; seat work interval incl. the payload's own first commit at 21:51:51Z (P) |
| filed -> SEEN+READY (1 -> 5) | **9532 s (2h38m52s)** | D -> B | D; the pre-READY interval, internally unsplit (row 3) |
| READY -> landed commit (5 -> 7) | **185 s (3m05s)** | B -> M | D; lander queue + apply wait for drain position 12 of 12 |
| landed commit -> LANDED note (7 -> 10) | **184 s (3m04s)** | M -> B | D; the sweep leg for position 12 — its floor term, since commit = drain end |
| **READY -> LANDED (total, 5 -> 10)** | **369 s (6m09s)** | B -> B | **measured** — both seconds stated (5, 10); shortest of the eleven stated rows |
| filed -> LANDED note (1 -> 10) | 9901 s (2h45m01s) | D -> B | D; a total, not a work time |
| first-commit legs -> READY (P) | 1041 s (17m21s) | P -> B | D; the audited row's own final-amendment interval before READY |

The subject's two landing legs are near-symmetric (185 s / 184 s, ratio
1.005), unlike the drain's first row git14 (858 s / 242 s): with the subject's
commit at the drain end (22:12:17Z), its commit->note leg carries no
drain-allocation term — 0 s + 184 s against git14's 95 s + 147 s — so
"last lands fastest after READY" is a pacing identity of a READY-FIFO drain,
not evidence the seat did anything faster (F3).

Pre-READY share: 9532 / 9901 = 96.3% of the subject's age precedes READY;
the landing leg is 3.7%. The subject's own predecessor cut measured the
same shape on its audited row (97.7% pre-squash, flip 2.3%;
`studies/git32-wave216-landing-1212.md:302-308`) — two consecutive cuts on
this seat now agree that the pre-READY interval, not the flip, holds the time.

## Cohort — the eleven stated rows of wave231 (hub seconds B; git seconds M)

Eleven rows carry both stated seconds in this brief (git1's row, drain
position 10, carries NIC hub seconds in the sibling tables and is excluded,
never interpolated). READY->LANDED over the eleven: min 369 s (git32),
median 737 s, mean 732.4 s, max 1100 s (git14). Filed->READY over the
eleven: min 4690 s, median 7512 s, max 16483 s (git3, filed 17:34:14Z).
The subject's filed->READY (9532 s) sits above the cohort median; its
pre-READY share (96.3%) is the second-highest of the eleven (git3 97.8%).

| Seat | filed (D) | SEEN+READY (B) | commit (M) | LANDED (B) | filed->READY (D) | READY->LANDED (D) |
|---|---|---|---|---|---|---|
| git14 | 20:00:53Z | 21:56:24Z | 22:10:42Z | 22:14:44Z | 6931 s | 1100 s |
| git13 | 20:18:08Z | 21:56:41Z | 22:10:46Z | 22:14:47Z | 5913 s | 1086 s |
| git25 | 19:30:16Z | 22:02:14Z | 22:10:53Z | 22:14:49Z | 9118 s | 755 s |
| git31 | 20:44:06Z | 22:02:16Z | 22:10:59Z | 22:14:53Z | 4690 s | 757 s |
| git30 | 18:49:22Z | 22:02:23Z | 22:11:04Z | 22:14:57Z | 11581 s | 754 s |
| git19 | 19:33:05Z | 22:02:44Z | 22:11:08Z | 22:15:01Z | 8979 s | 737 s |
| git36 | 19:58:09Z | 22:03:16Z | 22:11:13Z | 22:15:04Z | 7507 s | 708 s |
| git37 | 19:58:10Z | 22:03:20Z | 22:11:20Z | 22:15:06Z | 7510 s | 706 s |
| git40 | 19:58:12Z | 22:03:24Z | 22:11:31Z | 22:15:09Z | 7512 s | 705 s |
| git3 | 17:34:14Z | 22:08:57Z | 22:11:59Z | 22:15:16Z | 16483 s | 379 s |
| **git32 (subject)** | **19:30:20Z** | **22:09:12Z** | **22:12:17Z** | **22:15:21Z** | **9532 s** | **369 s** |

Cohort seconds cross-checked against the sibling tables
(`studies/git14-wave231-landing-1212.md:227-238`, `studies/git13-wave231-landing-1212.md`,
`studies/git19-wave231-landing-1212.md` — all 2026-12-12): the eleven
SEEN+READY and LANDED seconds agree cell-for-cell. Git order and hub order
both place the subject 12th/last; READY order places it 11th of the eleven
stated (git1 NIC) — the drain is READY-FIFO on the stated cells (55/55
concordant pairs, `studies/git14-wave231-landing-1212.md:248-255`).

## Findings

**F1 — The landing is verified five ways, and the subject is the drain's
last commit by construction.** One `--all --grep` hit (`3d33a76`), one file
+473/-0, parent `91db2a8` (git3, position 11), blob `88e50ee8` identical at
the sha and at HEAD `ba8c4b8`, ancestor of HEAD (exit 0). Hub flip 22:15:21Z
is the drain's last, 37 s after the first — both clocks place git32 last,
and the pairing rests on the row id in the commit subject, not on clock
proximity.

**F2 — The chain is complete at the ends, combined in the middle.** Filed
19:30:20Z (D), branch created 20:46:36Z (P), SEEN+READY one combined second
22:09:12Z (B), commit 22:12:17Z (M), LANDED 22:15:21Z (B). The push path
posts SEEN and READY as two notes (`burst/supervisor.py:536-538`), so the
combined second is a relay loss, not a single event: the SEEN second is NIC
and the 9532 s pre-READY interval cannot be split into claim wait vs seat
work from any record this seat can read. `notes_of` dropping the event `at`
(`burst/supervisor.py:101-106`) is the in-clone form of the same loss.

**F3 — READY->LANDED is a measured 369 s, the cohort's shortest, and the
split is symmetric (185 s + 184 s).** Against the drain's first row git14
(1100 s = 858 s queue + 242 s sweep), the subject READY'd last and its queue
term collapsed to 185 s because the lander reached it immediately at the
drain end. This is the pacing identity, not a seat-speed result: rewarding
"shortest READY->LANDED" would reward READYing last in a FIFO drain. The
honest cohort statement is the distribution (369-1100 s, median 737 s,
n=11 stated), not the minimum.

**F4 — First-try, on four independent legs.** (a) Exactly one mainline
commit names the row id; (b) the landed blob's own legs record a single
suite tail (`5093 passed, 4 skipped, 312 xfailed`, P) with no FIX restated;
(c) this brief names no FIX round for the subject (or any allocated seat);
(d) the payload itself records four self-amendments *before* READY
(`studies/git32-wave216-landing-1212.md:465-469`) — builder-side restatement
of its own legs, not a land-gate FIX under K05. Caveat: a FIX that never
reached a commit would leave no git trace; the claim is "no FIX evidence on
any store this seat can read", which is the same standard the brief uses.

**F5 — 96.3% of the age is pre-READY, and its interior is NIC.** Filed->READY
9532 s vs READY->LANDED 369 s (25.8x). Two candidate interior markers exist
and neither is the claim event: branch creation 20:46:36Z (P; filed->branch
4576 s, branch->READY 4956 s) and the payload's first-commit legs 21:51:51Z
(P; 1041 s before READY). If branch creation marks seat start, the seat
worked ~1h23m and waited ~1h16m for pickup; if it does not, both numbers
move. The one measurement that would settle it — the SEEN second — is the
combined relay of F2. Optimising the 369 s landing leg while the 9532 s leg
is unmeasured is optimising the measured 3.7%.

**F6 — The payload-carried readiness legs worked exactly as wave216's
lesson 1 prescribed, and this cut is their second live use.** The audited
row was the first to ship legs inside its payload (first commit `223616355956`
at 21:51:51Z, 462 lines; `:458-469`); the landed blob is 473 lines — the
+11-line landing tail the payload itself predicts mechanism for (four
self-amendments restating sha/CHECK numbers). Without those in-blob legs,
rows 5-6 and 12 of the evidence table would be NIC like the branch (row 9).
The form is no longer a proposal: it is the reason this audit has a
readiness half at all.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (the seat's standing form,
`studies/git32-wave216-landing-1212.md:356-360`): **G** = moves the goal,
passing and gain on unseen weeks (C6/C14), not more evidence; **M** =
measurability created, or a wrong number prevented, on the next similar
wave; **D** = decidable from records that exist today; **C** = cost (5 =
smallest); **N** = not an unchanged repeat of a prior cut's ask (5 =
re-formed). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Export SEEN and READY as two stamped seconds in the refill/landing relay — retire the combined `SEEN+READY` second.** The push path already posts them as two notes (`burst/supervisor.py:536-538`); the loss happens downstream, where this brief (and every sibling wave231 brief) relays one combined instant, and in-clone where `notes_of` drops the event `at` (`:101-106`). F5 shows the cost: a 9532 s interval (96.3% of age) that cannot be split into pickup wait vs seat work, on the second consecutive cut of this seat. Two seconds per row at landing converts the largest leg of every future audit from NIC-interior to arithmetic. | 4 | 5 | 5 | 4 | 5 | **23** |
| 2 | **Keep the payload-carried readiness legs as standing form, and add the two instants this cut wished it had: branch-create and first-commit.** Wave216's lesson 1 is now proven live twice (F6: +11-line tail auditable only because the legs rode in the blob). Extend the legs line with seat-branch creation instant and first-commit instant — both already known to the builder (`git rev-parse`/reflog at write time) — so the next audit's pre-READY split has P-tier markers even while the hub relay (lesson 1) is pending. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Work the pre-READY leg, not the landing leg: pickup + work-start latency is the cohort's time sink (median filed->READY 7512 s vs median READY->LANDED 737 s, n=11).** A 10x ratio measured on stated seconds. Any fleet change aimed at drain throughput should be sized against the 7512 s leg first; shaving the 184-242 s sweep cannot move row age by more than ~3%. | 4 | 4 | 5 | 3 | 4 | **20** |
| 4 | **Report drain latency as a distribution with the pacing identity named, never as a winner.** The subject's cohort-minimum 369 s is an artefact of READYing last into a FIFO drain (F3); git14's cohort-maximum 1100 s is the same identity read from the front. Publish min/median/max with n stated and both spans (95 s git / 37 s hub this wave), or the next audit will re-crown a rounding position as a performance result. | 2 | 4 | 5 | 5 | 4 | **20** |
| 5 | **Cite code by symbol and line together.** `notes_of` sits at `burst/supervisor.py:101-106` this run and was cited as `:102-106` in the predecessor cut; a range-only citation silently drifts. Carry the symbol; the line is a hint, not the anchor. | 2 | 3 | 5 | 5 | 4 | **19** |

**Winner: lesson 1 first — two stamped seconds (SEEN, READY) in the relay.**
First executable step: in the brief/relay writer that emits the per-seat
allocation lines, print the SEEN note second and the READY note second as
separate fields (both already exist hub-side as distinct notes,
`burst/supervisor.py:536-538`); red first — a synthesised two-note row must
fail to round-trip through the relay today (one combined second) and pass
after the change. Lesson 2's legs extension is builder-side and can land
with the next study regardless. Lessons 3-5 keep the measurement honest
about where time goes and how it is cited. This study itself is evidence,
not shipped gain (C14): the gain is the next wave measured with the split
seconds, on weeks no test here saw.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill11 brief (t_2612122219391ab039): git32 allocation done 2026-12-12T22:15:21Z, SEEN+READY todo 22:09:12Z; wave231 done 22:14:44Z-22:15:21Z; probes 22:14:18Z + 22:16:43Z OPEN=0; BURST 404-mirror rows; git26 stall-cut 22:06:50Z; scoped landed >=997 cycle231 | 2026-12-12 | data (0d) | Rows 3, 5, 10, 13; cohort hub seconds |
| S2 | Landed squash `3d33a76b52b616f0690d4c8bd16a95d92f69af31` (`git show`/`ls-tree`/`merge-base`/`--grep`, this run): parent `91db2a8`, committer 2026-12-12T22:12:17Z, 1 file +473/-0, blob `88e50ee8` == blob at HEAD `ba8c4b8`, ancestor exit 0 | 2026-12-12T22:12:17Z | tool/git (0d) | Rows 7-9; F1, F3 |
| S3 | Landed payload `studies/git32-wave216-landing-1212.md` (blob `88e50ee8`, 473 lines): STUDY note (`:52-105`), branch-create instant (`:27-29`), first-commit legs + suite tail (`:444-447`, `:458-469`), predecessor findings F5/F8 (`:302-329`) | 2026-12-12 | tool (0d) | Rows 2, 4-6, 12; F2, F4-F6 |
| S4 | Sibling wave231 studies: `studies/git14-wave231-landing-1212.md` (commit `ba8c4b8`, 2026-12-12T22:57:45Z; cohort table `:227-238`, READY-FIFO `:248-255`), `studies/git13-wave231-landing-1212.md` (2026-12-12), `studies/git19-wave231-landing-1212.md` (2026-12-12) | 2026-12-12 | tool (0d) | Cohort cross-check; F3 |
| S5 | Push-path + listener code read this run: `notes_of` drops the event `at` (`burst/supervisor.py:101-106`); SEEN then READY posted by the push path, sha from `git rev-parse HEAD` (`:535-538`) | 2026-12-12 (read this run) | tool (0d) | Rows 3, 5; F2; lessons 1, 5 |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method in `tests/test_fill23_claim_to_land_1210.py` (file commit 2026-12-11), validated 2026-12-10 | 2026-12-10/11 | method (2y) | Every filed instant (row 1) |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds), in tree at HEAD | 2026-12-12 (in tree) | tool (0d) | Age classes; CHECK |
| S8 | Wave231 drain replay this run: `git log 3a08b5a^..3d33a76` = 12 commits, committer stamps 22:10:42Z-22:12:17Z, one file each, contiguous first-parent | 2026-12-12 | tool/git (0d) | Freezes; F1; cohort git seconds |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference (freshness re-run this run
at the 2026-12-13 reference: dated=18 oldest=2026-12-10, exit 0, CHECK
output below). Proven math (not counted
as a source): all durations, shares (96.3%, 3.7%), ratios (25.8x, 1.005),
and the cohort min/median/mean/max over the eleven stated rows.

## Risks

- Hub instants (SEEN+READY, LANDED, probes, other-open-rows, scoped landed)
  are brief-relayed (tier B), never read from a live board this run; every
  hub leg inherits that tier.
- Filing instants rest on the row-id decode (S6); every age leg inherits it.
- The SEEN second is NIC (combined relay, F2): the 4576 s / 4956 s split at
  branch creation is a P-tier marker pair, not a claim measurement, and
  branch creation is not proven to be the claim event.
- git1's row (drain position 10) carries NIC hub seconds and is excluded
  from every cohort statistic; n=11 stated is never n=12.
- The READY legs are tier P (payload quoting itself); the READY-named
  first-commit sha is unreachable in this clone, so P-vs-M byte equality
  against the branch is impossible — the +11-line tail is P-vs-M against
  the landed blob only.
- "First-try" (F4) is a no-FIX-evidence claim over stores this seat can
  read; a FIX with no commit and no brief relay would be invisible.
- The pre-existing harness edit to `opencode.json` is not this row's work
  and is left unstaged; `git status --porcelain` shows it plus this file.

## FILES

studies/git32-wave231-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave231-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave231-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only
  this file added by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave231-landing-1212.md`
  -> **31**, exit 0 (floor >= 5 satisfied, Done-when 1; RED before the write:
  exit 2, file absent — measured this run, after the last edit to this file).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave231-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git32-wave231-landing-1212.md: dated=18
  oldest=2026-12-10 reference=2026-12-13` (checker sub-agent run this run).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed
  in 156.69s (0:02:36)**, exit 0 (checker sub-agent run this run, verbatim;
  this study adds no code, so the result is the baseline suite, and no check
  was weakened, skipped or re-run to obtain it).
- `git status --porcelain` read beside those runs shows the pre-existing
  unstaged harness `opencode.json` edit (left unstaged, named in Risks) and
  this studies file as this row's only added file. This file is 394 lines;
  the authoritative artifact is the committed blob, to be verified equal at
  the squash and at HEAD after landing (the row-8 check above).

## READY

READY: branch `burst/t_2612122219391ab039`; the pushed sha is read live at
push time (`git rev-parse HEAD`, supervisor form `READY burst/<rid> <sha12>`,
`burst/supervisor.py:535-538`) and is never copied into this file, so this
note cannot carry a stale sha. The study file
`studies/git32-wave231-landing-1212.md` is the only file this row adds; the
brief CHECK, freshness and suite outputs above go on the row note with this
READY, per Done-when 3. Stand-down (Done-when 0): the slug did not exist on
any ref at claim time and no sibling row landed it first.

## FILES

studies/git32-wave231-landing-1212.md (new — this file only)
