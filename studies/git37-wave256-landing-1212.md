# git37 wave256 landing 2026-12-13: seat git37's fill15 row t_26121302523735ff0f closes with READY->LANDED only bounded [357, 2142] s (READY second NIC in this brief; branch commit 117 s before its own SEEN stamp), 4th of 22 on both the commit and done clocks in the 03:48:52Z-03:50:09Z sweep (tier B), its landed artefact (`fc75803`, the wave252 study) reproducing its named CHECK numbers verbatim at this HEAD and recomputing 5 of 5 printed weighted scores exactly — while the pooled n=20 cohort shows queue median 1868 s against sweep median 193.5 s and identical READY/commit/done orders (189 of 190 pairs; one READY tie), and git4's allocation carries no SEEN or READY second at all

Study date: 2026-12-13 · Seat: git37 · Subject row: `t_26121302523735ff0f`
(SL-GOAL fill15, cycle252 replacements — this seat's own just-landed row, hub
done 2026-12-13T03:49:00Z, landed as commit `fc75803`) · This row:
`t_261213035721e7ad6a` (SL-GOAL fill22b, cycle256 replacements, filed
2026-12-13T03:57:21Z decoded).

FILES: studies/git37-wave256-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git37-wave256-landing-1212.md` was absent in this worktree (`ls`
  exit 2) and `git log --all --oneline -- studies/git37-wave256-landing-1212.md`
  returned 0 lines, so no sibling row landed this file first. This seat does
  not stand down.
- Brief CHECK red first (2026-12-13, before this write):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave256-landing-1212.md`
  exits 2 (no such file). The measured count on the READY note below is the
  green run.
- The subject row's landing is clean: exactly two `--all --grep` commits name
  the row id (one branch tip, one landed squash onto main, blob-identical),
  one file in each, and this brief names no FIX round for git37. No
  brief-not-readable / BRIEF-MIRROR wait applies to this seat; the BURST
  404-mirror claimed rows are other rows, cited and not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration present before this row's first edit (`git status` at
  run start), never staged by this row.

## Freezes (stated, never smoothed)

- Subject row filed 2026-12-13T02:52:37Z (row-id decode, tier D).
- Subject branch commit 2026-12-13T03:11:21Z (tier M, `e2cb5f7`); SEEN note
  2026-12-13T03:13:18Z (tier B, this brief) — 117 s *after* the branch
  commit (F8a). READY second: not stated in this brief ("READY per notes");
  tier NIC. Landed commit committer 2026-12-13T03:43:03Z (tier M, `fc75803`:
  `2026-12-12T22:43:03-05:00`); hub LANDED/done flip 2026-12-13T03:49:00Z
  (tier B).
- Sweep (tier B, this brief): the twenty-two allocated seats' done flips run
  03:48:52Z-03:50:09Z (77 s span, from the allocation lines); the brief's
  intent paragraph states the span start as 03:48:50Z, 2 s earlier, with no
  allocation line carrying 03:48:50Z (F8b). Their landed commits run
  03:41:50Z-03:46:56Z (306 s span, tier M, this run); the twenty rows with
  stated READY seconds pass READY>=filed and READY'd 03:12:59Z-03:22:49Z
  (590 s span, tier B).
- Leader probes (tier B, this brief): 03:51:09Z and 03:54:02Z, OPEN=0 on the
  identical zero-set on each probe. Both probes follow this subject's flip
  (by 129 s and 302 s, F7).
- Clone HEAD freeze: `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`, committer
  2026-12-13T03:59:20Z (git, tier M) — 620 s *after* the subject's hub done
  flip, so this freeze (unlike the wave252 audit's) can and does observe
  the flip's commit; audit run 2026-12-13 starting 04:04:21Z (`date -u`,
  this run); baseline full suite at this HEAD before the first edit
  returned the counts carried in S9.
- This row filed 2026-12-13T03:57:21Z (decode, tier D) — 501 s after the
  subject's LANDED flip, which is why this study exists; the HEAD freeze
  committer sits 119 s after this row's filing decode.
- Brief context at cycle256 (tier B, quoted not re-measured): READY remainder
  pending lander at last scan, 7 claimed READY (git1, git2x3, git3, git5,
  git8) + fill23 mirror-only claimed awaiting seat runs; BURST rows
  claimed/todo on 404-mirror (fill23/fill2 briefs); scoped landed >=1192
  (cycle256); restore target open >=50 and every-seat >=1.

## STUDY note (5 parts, FIRST-GO, before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`, FIRST-GO line, this checkout)
names `tools/test_study_door.py` as this note's check; that path does not
exist here (`ls` exit 2 this run; `tools/` holds only
`study_freshness_check.py`), so per this seat's standing precedent
(`studies/git37-wave252-landing-1212.md:58-63`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill22b git37 allocation: audit this seat's own just-landed row
  `t_26121302523735ff0f` (hub done 2026-12-13T03:49:00Z; SEEN 03:13:18Z;
  READY per notes) from hub row/note evidence to dated sources plus one
  ranked conclusion: its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated sources
  and a ranked fleet lesson (first = do first). One new file, this slug;
  nothing else changes.
- **BEST:** extend this seat's own wave252 method rather than importing a
  sibling's form: verify the landing from git (now two commits naming the
  row — branch tip plus landed squash — with three-way blob equality),
  keep the two clocks apart, recompute every derived leg and the subject
  artefact's own printed scores from labelled inputs, then re-run the
  subject artefact's named CHECK commands at the current HEAD and grade
  its numbers separately from its prose. New this cut: where the brief
  states a separate SEEN second but no READY second (this seat, and git4
  for both), READY->LANDED is reported as conditional bounds
  [landed->done, SEEN->done], never pointed by substituting SEEN or a
  commit for READY; and every brief-relayed READY second is validated
  READY >= filed before pooling (all 20 pass this cycle; closest git36 by
  1254 s). No new tool.
- **DATA:** measured this run at HEAD `1d13db1` (committer 03:59:20Z on
  2026-12-13). Subject landed commit
  `fc7580331742243f281cc9ba8cdbf4947fa511fe` (committer 03:43:03Z), parent
  `104e79c` (git23-wave251 landed, measured), child `ffa2d2e` (git18-wave251
  landed, its parent measured as `fc75803`), one file
  `studies/git37-wave252-landing-1212.md` +496/-0, blob
  `c9c08cadecf9fbef34465497f4273261b4bb75e5` identical at the branch tip
  `e2cb5f7`, at the landed commit and at HEAD, empty diff to HEAD (0 bytes),
  ancestor of HEAD and of `origin/main` (exit 0), exactly two `--all --grep`
  hits for the subject row (branch tip 03:11:21Z plus landed squash), and
  the seat branch ref `origin/burst/t_26121302523735ff0f` still surviving.
  The twenty-two brief-carried rows' landed commits located by row-id grep
  this run: span 03:41:50Z-03:46:56Z, subject at position 4 of 22 on both
  the commit and done clocks. Subject artefact CHECK re-run at HEAD:
  `studies/git37-wave252-landing-1212.md` greps 38 date lines and freshens
  exit 0 with `dated=11 oldest=2026-12-12 reference=2026-12-13` — both
  verbatim against its in-blob READY line; its five printed weighted scores
  recompute 5/5 exact at weights 0.40/0.30/0.30 (this run); baseline suite
  at this HEAD before any edit: `5093 passed, 4 skipped, 312 xfailed`.
  Hub seconds come from this brief only — `notes_of` drops note `at`
  (`burst/supervisor.py:102`) — so every hub second is tier B. Row-id decode
  method: `tests/test_fill23_claim_to_land_1210.py:147` (Filing definition,
  read this run).
- **PLAN:** (1) stand-down + brief CHECK red; (2) identity of `fc75803` and
  its branch tip `e2cb5f7` (three-way blob, parent/child, ancestors, refs)
  plus the twenty-two-row cohort replay with READY>=filed validation and
  bounds (not points) where READY is NIC; (3) evidence table grading each
  chain leg, with NIC stated where the brief is silent (claim/pulse,
  READY second and sha for this seat); (4) legs on labelled inputs (stdlib
  datetime, this run) and the cohort table at n=20 pooled + git37/git4
  flagged; (5) re-run the subject artefact's CHECK numbers and recompute
  its printed weighted scores at this HEAD; (6) findings, scored ranked
  conclusion with a named winner, dated sources, Risks, CHECK + freshness
  + full suite; (7) reader + checker sub-agents for read-back and the run.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave256-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell and NIC cells named, LANDED second 03:49:00Z (B) with
  landing sha `fc75803…` identified from the object graph (M); READY->LANDED
  stated as the conditional bound [357, 2142] s, never a substituted point;
  first-try graded on counted evidence (2 commits, blob-identical);
  subject artefact CHECK numbers re-run and graded numbers-vs-prose
  including its printed weighted scores; relayed READY seconds validated
  READY>=filed before pooling (all 20 pass, closest stated); >=5 dated
  sources inside thresholds (freshness exit 0); ranked conclusion winner
  first; n=20 pooled limit stated, never pooled to twenty-two; every
  commit this row makes touches this one studies file only and
  `git status --porcelain` then shows nothing but the pre-existing harness
  `opencode.json` edit, never staged; full suite green with its count on
  the RESULT line.

## Question

The subject row is this seat's own fill15 row, filed 2026-12-13T02:52:37Z (D),
branch commit 03:11:21Z (M) — 117 s before its SEEN stamp 03:13:18Z (B) —
landed commit 03:43:03Z (M) at position 4 of 22 in the sweep batch, flipped
done 03:49:00Z (B) inside the 03:48:52Z-03:50:09Z sweep. What is its honest
note chain, what can be said of its READY->LANDED when this brief states no
READY second, was it first-try, does the artefact it landed survive the
re-run test its own text prescribes — and what does a ~1868 s median queue
against a ~194 s median sweep, with orders identical across the batch, say
about reading this drain?

Answer, up front: the landing is on main, verified from the object graph
(F1); the chain is complete through a *separate* SEEN second this cycle but
its READY second and sha are NIC for this seat, so READY->LANDED is a
conditional bound [357, 2142] s, not the measured point the wave252 audit
could state (F2, F3); **first-try** on counted evidence (F4); across the
twenty pooled rows the READY, commit and done orders are identical
(189 of 190 pairs, one READY tie), so totals track batch position, not
seats (F5); the subject artefact's CHECK numbers reproduce verbatim at
this HEAD (grep, freshness and suite counts identical) and all five of its
printed weighted scores recompute exactly (F6); both leader probes follow
this flip (+129 s, +302 s) (F7); and two brief/clock anomalies stay visible:
the branch commit precedes the SEEN stamp by 117 s (F8a) and the intent
paragraph's sweep start 03:48:50Z matches no allocation line (F8b).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD `1d13db1`,
freeze 03:59:20Z on 2026-12-13), **B** (brief-relayed: this row's fill22b
brief; the hub board is not in this clone), **D** (derived: row-id
first-12-digits YYMMDDHHMMSS UTC decode per
`tests/test_fill23_claim_to_land_1210.py:147`, or stdlib `datetime`
subtraction on labelled inputs, computed this run), **B-text** (quoted by a
file inside this clone) or **NIC** (searched for, not found; never
interpolated). Two clocks are kept apart: `commit_at` (committer UTC, M)
and `note_at` (hub note, B). Landing identity is tested from the object
graph: `--all --grep` hits, `git show` stat, parent/child chain,
`merge-base --is-ancestor`, and blob equality branch tip vs landed commit
vs HEAD. Every brief-relayed READY second is validated READY >= filed (D)
before pooling; a relay that fails is flagged, never pooled (F5). Where a
READY second is NIC, only conditional bounds are stated (F3).

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_26121302523735ff0f` (digits `261213025237`) | 2026-12-13T02:52:37Z | D (decode) | Filing clock; also the wave252 study's own row (B-text, subject artefact header) | Claim time or claimant |
| 2 | Claim / BURST-404 / BRIEF-MIRROR / pulse flip to todo | **not stated for this seat in this brief** (allocation line states only SEEN and done; BURST 404-mirror rows named are other seats') | NIC | Only that the row was todo by row 3 | Any split of the 1241 s filed->SEEN leg into queue vs work |
| 3 | SEEN note (`SEEN: pytest on the branch: …`, produced at `burst/supervisor.py:537`) | **2026-12-13T03:13:18Z, stated separately** | B | A SEEN with its own second exists this cycle (wave252's combined-second gap closed for this seat) | The READY second — see row 5 |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present, 5-part (`studies/git37-wave252-landing-1212.md:56-129`) | B-text (in blob) | The landed attempt carried the FIRST-GO note | That the kit's named door test ran — `tools/test_study_door.py` absent (this run) |
| 5 | READY note (at/by/sha) | existence only: brief states "READY per notes"; **second NIC, sha NIC in this brief** (supervisor note form `burst/supervisor.py:538` carries branch + sha12, but no relay of either reaches this clone for git37; contrast git39's relayed sha `0e8d22e7f1be`, corroborated this run as its branch commit) | B (existence) / NIC (second, sha) | The row self-flagged READY at some second between SEEN and landing (conditional, F3) | A READY->LANDED point value |
| 6 | FIX round(s) after READY | none named in this brief for git37; exactly two `--all --grep` commits name the row (branch tip + landed squash) with blob-identical payloads (M) | B negative / M negative | No FIX left a second branch commit or a delta between branch tip and landed commit | A hub-side FIX stream — unpublished in this clone; see F4 |
| 7 | Landed commit naming seat git37 + row id | **`fc7580331742243f281cc9ba8cdbf4947fa511fe`**, committer 2026-12-13T03:43:03Z, parent `104e79c…` (git23-wave251 landed), child `ffa2d2e…` (git18-wave251 landed, parent = this sha, committer 03:44:11Z, 68 s later), cohort position 4 of 22, one file +496/-0 | M | This batch's landing commit for this row exists in the clone; position pinned by the parent/child chain and the twenty-two-row replay, not by clock proximity | Any note-leg second |
| 8 | Squash equivalence | blob `c9c08cadecf9fbef34465497f4273261b4bb75e5` identical at branch tip `e2cb5f7:`, at `fc75803:` and at `HEAD:`; diff to HEAD 0 bytes; ancestor of HEAD and of `origin/main` (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — and byte-for-byte the branch tip that was READY'd | That no later row re-touched the file (one path commit on main, row 6) |
| 9 | Pre-land seat branch | ref **survives**: `origin/burst/t_26121302523735ff0f` tip `e2cb5f7` (committer 2026-12-13T03:11:21Z, parent `fead2d0…`), this run | M | The pre-squash tip is recoverable this cycle (wave252's subject branch was pruned); its committer second precedes the SEEN stamp by 117 s (F8a) | The READY-named sha — the tip is the only branch commit, but the brief does not name it as the READY sha |
| 10 | Hub LANDED flip | 2026-12-13T03:49:00Z | B (brief) | Position on the hub clock; landed->done 357 s (D, F3) | Git identity — pairing rests on the row id in the commit subject |
| 11 | LANDED note sha/at | hub-side note not in clone; the commit it recorded is `fc75803…` | NIC (note) / M (commit) | The sha a LANDED note for this row must have recorded is pinned from the object graph | The note's own text |
| 12 | Landing-time suite for the subject | in-blob `5093 passed, 4 skipped, 312 xfailed` (subject artefact READY section, its HEAD `fead2d0`); baseline re-run at HEAD `1d13db1` this run: `5093 passed, 4 skipped, 312 xfailed` (S9) | B-text / M (re-run) | The counts reproduce at this HEAD (F6) | A count at any other commit |
| 13 | Leader OPEN=0 probes | 03:51:09Z (129 s **after** this flip) and 03:54:02Z (302 s after) | B | The seat was zeroed by the sweep; both probes can observe this row's flip (F7) | The probes' scope beyond the twenty-two listed seats |
| 14 | Audit freeze for this study | HEAD `1d13db1` committer 2026-12-13T03:59:20Z (620 s after the flip); audit run from 04:04:21Z | M | The state every M cell above was read at | Hub timing of the flip itself |

Read strictly: rows 7-9 are the strongest facts (M). Row 5 is the weakest
cell in this seat's chain this cycle — the brief separates SEEN (row 3,
closed) but relays READY only as existence, so the 2142 s SEEN->LANDED leg
cannot be tightened to a READY leg (F2, F3).

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN (1 -> 3) | 1241 s (20m41s) | D -> hub note (B) | D; claim + pulse + work inseparable (row 2 NIC) — 36.7% of filed->LANDED |
| filed -> branch commit (1 -> 9) | 1124 s (18m44s) | D -> committer (M) | D; the work was committed before the SEEN stamp (F8a) |
| branch commit -> SEEN (9 -> 3) | **-117 s (inverted)** | committer (M) -> hub note (B) | D on labelled inputs; two clocks disagree with supervisor order (F8a) |
| SEEN -> landed commit (3 -> 7) | 1785 s (29m45s) | hub note (B) -> committer (M) | D; includes lander queue until the batched landing |
| branch commit -> landed commit (9 -> 7) | 1902 s (31m42s) | committer (M) -> committer (M) | M-derived; squash wait on the git clock alone |
| landed commit -> LANDED note (7 -> 10) | **357 s (5m57s)** | committer (M) -> hub note (B) | D; the sweep leg at cohort position 4 of 22 |
| SEEN -> LANDED (3 -> 10) | 2142 s (35m42s) | hub note (B) -> hub note (B) | D; an upper bound on READY->LANDED, not the leg itself |
| **READY -> LANDED (5 -> 10)** | **[357, 2142] s conditional bounds** | hub note (B, second NIC) -> hub note (B) | **bound only** — lower bound assumes READY <= landed commit, upper assumes SEEN <= READY (supervisor order, `burst/supervisor.py:537-538`); width 1785 s = the SEEN->landed leg |
| filed -> LANDED note (1 -> 10) | 3383 s (56m23s) | D -> hub note (B) | D; a total, not a work time |
| LANDED note -> probe 03:51:09Z (10 -> 13) | 129 s | hub note (B) -> hub probe (B) | D; exact, probe second stated |
| LANDED note -> probe 03:54:02Z | 302 s | hub note (B) -> hub probe (B) | D; exact |
| LANDED note -> this row filed (10 -> refill) | 501 s | hub note (B) -> D | D; seat-zero -> refill reaction for the wave256 cycle |
| landed commit -> clone HEAD committer (03:59:20Z) | 977 s | committer (M) -> committer (M) | M-derived; this freeze follows the flip (contrast wave252 F8b) |

## The sweep cohort at n=20 pooled + git37/git4 flagged — one batch, orders identical (M commits; hub seconds B)

This brief carries SEEN+READY and done seconds for twenty of the
twenty-two allocated seats; git37 carries a separate SEEN second only
(READY NIC) and git4 carries neither. All twenty stated READY seconds pass
the READY>=filed validation (closest: git36, READY 1254 s after its filing
decode). Computed this run on the brief seconds and the measured landed
commits:

1. **All three orders identical, 20/20 sequences.** READY order = commit
   order = done order for the twenty pooled rows (189 of 190 pairs
   concordant on every clock pair, this run; the sole exception is the
   git36/git49 READY tie at 03:13:29Z, resolved the same way on the commit
   and done clocks). git37 sits 4th of 22 on both the commit and done
   clocks.
2. **The queue dominates; the sweep is not constant this wave.** Queue
   (READY->commit) at n=20 runs 1443-1941 s (498 s spread, median 1868 s);
   sweep (commit->note) runs 189-422 s (233 s spread, median 193.5 s);
   totals run 1637-2153 s (median 2129.5 s). The sweep's wide first half
   (422/396/377/291/269/229/212/200 s for the eight earliest commits) is
   compression arithmetic: commits spread over 302 s pooled (03:41:50Z-
   03:46:52Z) into flips compressed into 74 s pooled (03:48:52Z-03:50:06Z),
   so early commits absorb the spread as sweep; the twelve later commits
   sit in a tight 189-196 s sweep band. Totals track READY spacing read
   through that compression, never seats.
3. **Contrast with the predecessor wave, stated not pooled.** Wave252's
   fourteen-row batch showed queue median 665.5 s, sweep 172-195 s (median
   173 s), total median 838 s — a ~25 s sweep band. This twenty-two-seat
   sweep's queue median is 2.8x longer (1868/665.5, ratio of medians) and
   its sweep band is ~10x wider (233 s vs 23 s spread), because its commits
   spread 306 s (63 s in wave252) ahead of compressed flips. A sweep-only
   reading understates the median pooled wait ~11.0x here (2129.5/193.5,
   ratio of medians) against 4.7x for the wave252 subject.

Per-row queue/sweep/total (s, computed this run; READY and done tier B,
commit tier M), ordered by READY, pooled n=20:

| Seat | READY | Commit | Done | Queue | Sweep | Total |
|---|---|---|---|---|---|---|
| git26 | 03:12:59Z | 03:41:50Z | 03:48:52Z | 1731 | 422 | 2153 |
| git21 | 03:13:07Z | 03:42:18Z | 03:48:54Z | 1751 | 396 | 2147 |
| git23 | 03:13:11Z | 03:42:40Z | 03:48:57Z | 1769 | 377 | 2146 |
| git18 | 03:13:21Z | 03:44:11Z | 03:49:02Z | 1850 | 291 | 2141 |
| git36 | 03:13:29Z | 03:44:35Z | 03:49:04Z | 1866 | 269 | 2135 |
| git49 | 03:13:29Z | 03:45:20Z | 03:49:09Z | 1911 | 229 | 2140 |
| git30 | 03:13:31Z | 03:45:39Z | 03:49:11Z | 1928 | 212 | 2140 |
| git31 | 03:13:44Z | 03:45:53Z | 03:49:13Z | 1929 | 200 | 2129 |
| git39 | 03:13:47Z | 03:46:02Z | 03:49:18Z | 1935 | 196 | 2131 |
| git41 | 03:13:49Z | 03:46:10Z | 03:49:23Z | 1941 | 193 | 2134 |
| git24 | 03:14:04Z | 03:46:18Z | 03:49:30Z | 1934 | 192 | 2126 |
| git48 | 03:14:05Z | 03:46:23Z | 03:49:35Z | 1938 | 192 | 2130 |
| git43 | 03:14:57Z | 03:46:27Z | 03:49:38Z | 1890 | 191 | 2081 |
| git25 | 03:15:06Z | 03:46:32Z | 03:49:41Z | 1886 | 189 | 2075 |
| git28 | 03:15:25Z | 03:46:35Z | 03:49:46Z | 1870 | 191 | 2061 |
| git34 | 03:16:49Z | 03:46:37Z | 03:49:49Z | 1788 | 192 | 1980 |
| git44 | 03:19:02Z | 03:46:40Z | 03:49:51Z | 1658 | 191 | 1849 |
| git22 | 03:19:35Z | 03:46:42Z | 03:49:54Z | 1627 | 192 | 1819 |
| git7 | 03:20:59Z | 03:46:47Z | 03:49:58Z | 1548 | 191 | 1739 |
| git11 | 03:22:49Z | 03:46:52Z | 03:50:06Z | 1443 | 194 | 1637 |

Flagged, not pooled: git37 — SEEN 03:13:18Z stated separately (B), READY
second NIC, branch commit 03:11:21Z (M, `e2cb5f7`, before SEEN), landed
03:43:03Z (M, `fc75803`), done 03:49:00Z (B); SEEN->done 2142 s,
landed->done 357 s, READY->LANDED bounded only (F3). And git4 — no SEEN or
READY second in this brief at all (NIC), landed 03:46:56Z (M, `c4dedcc`,
the SL-PLAN round 40 commit for its row), done 03:50:09Z (B); its queue,
sweep-as-READY-leg and total are all uncomputable from brief seconds.

## Findings

F1. **The subject landing is on main: identity from the object graph.**
`git log --all --grep=t_26121302523735ff0f` returns exactly two commits
this run (HEAD `1d13db1`): branch tip `e2cb5f7` (committer 03:11:21Z,
parent `fead2d0`) and landed `fc75803` (committer 03:43:03Z, parent
`104e79c` — git23's wave251 landed commit); `git show` on the child
`ffa2d2e` (git18's wave251 landed commit, committer 03:44:11Z, 68 s later)
names `fc75803…` as its parent, and the twenty-two-row replay pins cohort
position 4 of 22 from the object graph; `merge-base --is-ancestor fc75803
HEAD` and `--is-ancestor fc75803 origin/main` both exit 0; blob `c9c08ca…`
is identical at the branch tip, at the landed sha and at HEAD with an
empty diff. The subject's one file landed +496/-0. PASS-ID, not
PARTIAL-NOTE. Deviation from wave252's subject: the seat branch ref
survives (`origin/burst/t_26121302523735ff0f` = `e2cb5f7`), so the
pre-squash tip is recoverable this cycle (row 9).

F2. **The chain is complete through SEEN; READY is the open cell.** (a) The
claim/pulse second: this brief states no claim or pulse second for git37,
so the 1241 s filed->SEEN leg is an undifferentiated queue-plus-work
total. (b) The separate SEEN second: stated this cycle (03:13:18Z) — the
wave252 audit's combined-SEEN+READY gap is closed for this seat. (c) The
READY second and sha: the brief relays READY as existence only ("READY per
notes"), so neither the READY second nor the READY-named sha12 the
supervisor posts (`burst/supervisor.py:538`) reaches this clone for git37;
git4's allocation is worse, carrying no SEEN or READY second at all. The
gap moved one cell downstream from wave252's audit, it did not close.

F3. **READY->LANDED for this seat is a bound, [357, 2142] s — and the
cohort shows why the bound's upper end is the honest headline.** No
interior NIC leg is needed for the bounds: landed->done 357 s (M,B) is the
floor conditional on READY <= landed commit, and SEEN->done 2142 s (B,B)
is the ceiling conditional on SEEN <= READY, both orderings from the
supervisor's own post order (`burst/supervisor.py:537-538`). Width 1785 s
is exactly the SEEN->landed leg, i.e. the price of one missing second.
Cohort-wide at n=20 (this run): queue [1443 s, 1941 s] median 1868 s,
sweep [189 s, 422 s] median 193.5 s, total [1637 s, 2153 s] median
2129.5 s. This seat's ceiling 2142 s sits 13 s above the cohort total
median — consistent with a READY second shortly after SEEN, but
"consistent" is not a measurement and no point value is claimed.

F4. **First-try, evidenced on counted negatives.** Two commits name the row
id (M): one branch commit, one landed squash, blob-identical payloads — no
post-READY delta reached main; the brief names no FIX round for git37
(B negative); the artefact carries one STUDY note and no FIX round of its
own (B-text); its in-blob suite line records the baseline counts (row 12).
Cohort context (M, `--all --grep` hit counts this run): 12 of 22 rows sit
at the same clean n=2 (one branch tip + one landed), 7 at n=3 and 3 at n=4
(restatement commits on the branch). Stated limit, as the subject artefact
stated its own: the hub FIX-note stream is unpublished in this clone, so
"no FIX was ever posted" is stronger than this file claims — what is
counted is that no FIX left a second branch commit, a salvage, or a named
hold for this seat.

F5. **In a batched landing, totals track batch position, not seats — and
this cycle no relayed second needed excluding.** The table above: READY
order = commit order = done order sequenced identically for the twenty
pooled rows, 189 of 190 pairs concordant on every clock pair (the git36/
git49 READY tie at 03:13:29Z is the exception, resolving identically on
commit/done). All twenty READY seconds pass READY>=filed (closest git36
by 1254 s; computed this run) — unlike wave252's byte, no stale relayed
second is caught here, because the two unpoolable rows (git37, git4) are
NIC, not stale. git37 — 4th to commit, 4th to done — has a 357 s sweep
leg purely because its commit landed early (03:43:03Z) into flips
compressed at 03:48:52Z+. The honest unit of comparison is the batch
position, never the seat, on a single wave.

F6. **The subject artefact's CHECK numbers reproduce verbatim, and its
printed scores are clean again.** Re-run at HEAD `1d13db1` this run:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git37-wave252-landing-1212.md` = 38 date lines — exactly the value
its READY section recorded. The freshness tool on it exits 0 and prints
the identical summary it quoted (`dated=11 oldest=2026-12-12
reference=2026-12-13`). Recomputing its five printed weighted scores from
its printed inputs at weights 0.40/0.30/0.30 (subject artefact ranked
table), this run: 4.70 / 4.60 / 4.40 / 4.30 / 4.00 all recompute exactly.
The baseline suite at this HEAD returns `5093 passed, 4 skipped, 312
xfailed`, identical counts to its in-blob line at its own HEAD (row 12).
Grade: CHECK output 2 of 2 reproduced verbatim, printed scores 5 of 5
exact.

F7. **Both probes follow this flip.** 03:51:09Z is 129 s after the
03:49:00Z flip and 03:54:02Z is 302 s after it, so either probe can be
this sweep's observation probe, and the two probes' identical OPEN=0
result on the same twenty-two-seat zero-set is a consistent double
observation, not a race against the sweep. Scope limit: the brief states
the zero-set as the twenty-two allocated seats; open counts beyond them
are not re-measured here.

F8. **Clock and relay anomalies this cut states plainly.** (a) The
subject's branch commit (03:11:21Z, M) *precedes* its SEEN stamp
(03:13:18Z, B) by 117 s — inverted against the wave252 subject, whose
SEEN+READY stamp preceded its commit by 692 s, and against a naive
reading of supervisor order (SEEN posted at `burst/supervisor.py:537`
immediately before READY at :538, on a branch the checker already ran).
The likely mechanics (agent commits, supervisor scans and stamps after)
are not measured here; what is measured is that commit_at cannot be used
as a work-start or SEEN-ordering bound for this row, which is one more
reason F3 reports bounds. (b) The brief's intent paragraph states the
sweep done span as 03:48:50Z-03:50:09Z; the earliest allocation line
carries 03:48:52Z (git26). The 2 s difference is unexplained by any line
in this brief (NIC) and touches no leg in this file (all legs use
allocation seconds). (c) This clone's HEAD committer (03:59:20Z) follows
the hub flips by 620 s for this seat, while the landed commits precede
their flips by 189-422 s pooled: git landed before the hub flipped, so
the 357 s sweep leg is hub-bookkeeping latency on top of an already-landed
commit, and no M cell here bounds hub-clock lag tighter than that leg.

F9. **Other open rows at freeze, cited honestly.** READY remainder pending
lander (7 claimed READY: git1, git2x3, git3, git5, git8) plus fill23
mirror-only claimed rows, BURST rows claimed/todo on 404-mirror, scoped
landed >=1192 (cycle256), and the restore target open >=50 / every-seat
>=1 are brief tier B and are not re-measured here. This row's own brief is
readable, so no BRIEF-MIRROR wait applies to this seat.

## Ranked conclusion (first = do first)

Weights inherited unchanged from this seat's wave249/wave252 audits so
scores stay comparable across the seat's line
(`studies/git37-wave252-landing-1212.md` ranked table): comparability
0.40, cost/risk 0.30 (5 = cheapest to adopt today), measurability 0.30.
Scores 1-5, justified by F1-F9 — with every weighted cell recomputed from
its printed inputs this run (the F6 lesson applied to this table itself).

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Export per-row clock seconds at landing — claim/pulse, SEEN and READY as separate fields, not one combined or omitted second — validated at emission (filed <= claim <= SEEN <= READY <= landed)** — in the landing pass (`superleader/landing_process.py:347` `RowResult` definition carries no timestamp field, re-read this run) with a test asserting the fields emit per row and a stale or inverted second fails red naming the field. This cut proves the gap moved downstream, not closed: SEEN now arrives separated (F2b) yet READY is still existence-only for this seat and wholly absent for git4 (F2c), forcing bounds where wave252 could state a point (F3); and the branch-commit/SEEN inversion (F8a) shows unvalidated cross-clock seconds actively mislead | 5 | 4 | 5 | **4.70** |
| 2 | **Re-run a landed artefact's named CHECK commands at the audit HEAD and recompute its printed scores, grading numbers separately from prose** — re-applied here: grep 38 and the identical freshness summary reproduce verbatim at HEAD `1d13db1` (F6), and recomputing the subject's five weighted cells confirms 5/5 exact. Cheap, no code change, and the only test that separates a measured artefact from a placeholder one | 4 | 5 | 5 | **4.60** |
| 3 | **Budget READY->LANDED as queue + sweep, publish batch position beside any per-seat figure, and never quote a sweep-only latency** — measured here at cohort medians 1868 s queue + 193.5 s sweep, total median 2129.5 s (F3); orders identical 189/190 (F5). A commit->note-only SLA understates the median pooled wait ~11.0x (ratio of medians), and this seat's 357 s sweep is early-position compression, not seat speed. Depends on rule 1's export for per-row queue terms beyond brief-carried seconds, hence ranked below it | 5 | 4 | 4 | **4.40** |
| 4 | **Validate every brief-relayed READY second against the row-id filing decode (READY >= filed) before pooling it into any cohort band** — executable today with no code change: all 20 pass this cycle (closest git36 by 1254 s, F5), and the two exclusions are NIC rows, not stale relays; wave252's git43 relay (fails by 2426 s) is the standing proof of what unvalidated pooling admits. One decode per row, stated exclusions, never a silent pool | 4 | 5 | 4 | **4.30** |
| 5 | **Verify the landed sha from the object graph before writing any chain cell** — grep hits, stat, parent/child, ancestor, blob equality branch tip vs landed vs HEAD (F1). This cycle the five-way check must also expect the deviation it found: two commits name the row and the seat branch ref survives (F1), where wave252's subject had one commit and a pruned ref — identity rests on the graph either way, and the surviving branch tip makes the READY-leg git clock measurable (row 9) where the hub second stays NIC | 4 | 5 | 3 | **4.00** |
| 6 | **Where a READY second is missing, quote conditional bounds, never a substituted point** — new this cut: for this seat READY->LANDED is [357, 2142] s (F3), and substituting SEEN (2142 s) or the branch/landed commit (1902/357 s) as "READY" would fabricate a precision the brief does not carry; each bound names the ordering assumption it rests on. Cheapest rule on the table, lowest comparability because bounds do not pool — hence last, but binding on every audit that hits an NIC READY | 3 | 5 | 3 | **3.60** |

**Winner: rule 1, executed first.** Rules 2-6 are all executable today on
brief-carried seconds and are ordered behind it only because rule 1 is
what makes them readouts instead of replays on the next drain — this cut
is the third consecutive seat audit (wave249, wave252, wave256) to find
the missing-second gap alive, at a different cell each time (F2), which
only emission-time export plus validation stops at the source. First
executable step (no code in this study row, which may touch only its one
studies file): extend `RowResult` emission in the landing pass with
`claim_at`, `seen_at`, `ready_at`, `landed_sha`, `landed_at` per row and
assert `filed_at <= claim_at <= seen_at <= ready_at <= landed_at`; its
test feeds a two-row queue with a combined SEEN+READY note, a
carried-over READY second, and a branch commit stamped before SEEN, and
asserts emission fails red naming the offending field. Check:
`python3 -m pytest -q` (full suite) plus the new test file's own run.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill22b brief (git37 allocation: subject row done at 03:49:00Z; SEEN 03:13:18Z separate, READY per notes; twenty-two allocations with SEEN+READY/done seconds; sweep intent span 03:48:50Z-03:50:09Z; probes 03:51:09Z and 03:54:02Z OPEN=0; READY remainder + fill23 mirror rows; scoped landed >=1192 cycle256) | 2026-12-13 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `1d13db1` (committer freeze 03:59:20Z): object-graph identity of `fc75803` and branch tip `e2cb5f7`, parent `104e79c`, child `ffa2d2e` naming `fc75803` as parent, three-way blob equality, empty diff, ancestor checks, two-hit grep counts, surviving `origin/burst/t_26121302523735ff0f` ref, stand-down probes, UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed artefact `studies/git37-wave252-landing-1212.md` (commit `fc75803`, committer 03:43:03Z that day, +496/-0): STUDY note, evidence table, legs, ranked table and READY section carrying no self-sha by design; its CHECK numbers and printed scores re-graded in F6 | 2026-12-13 | tool (within 60d) |
| S4 | Subject's predecessor artefact `studies/git37-wave249-landing-1212.md` read at HEAD this run via the subject's citations: the seat-line method (object-graph identity, two clocks, re-run-the-CHECK grading) this cut extends | 2026-12-13 | tool (within 60d) |
| S5 | Sweep cohort replay this run: the twenty-two allocated rows' landed commits located by row-id grep at HEAD `1d13db1`, committer span 03:41:50Z-03:46:56Z, subject at position 4 of 22; per-row queue/sweep/total computed from S1 seconds against these commits; READY seconds validated against filing decodes (all 20 pass, closest git36 1254 s); git37 READY and git4 SEEN/READY excluded as NIC (F2, F5) | 2026-12-13 | measured (within 60d) |
| S6 | `burst/supervisor.py` lines 102, 537-538 (read at HEAD this run): `notes_of` drops note `at`; the SEEN note text posted immediately before the READY note form carrying branch + sha12, only when the branch test count is zero | 2026-12-13 | tool (within 60d) |
| S7 | `superleader/landing_process.py` line 347 (read at HEAD this run): `RowResult` definition carries no timestamp field, the gap rule 1 extends | 2026-12-13 | tool (within 60d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py` Filing definition at line 147 (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method used for every D filing clock in this file | 2026-12-13 | method (within 2y) |
| S9 | Baseline full-suite run at HEAD `1d13db1` before any edit this row made: `5093 passed, 4 skipped, 312 xfailed` (exit 0, 107.67 s) — graded against the subject artefact's in-blob landing-time line in F6 | 2026-12-13 | measured (within 60d) |
| S10 | `tools/study_freshness_check.py` header lines 1-8 (read at HEAD this run): the dated-source definition and 60-day / 2-year freshness thresholds used for the age classes above, plus `burst/KIT_PREAMBLE.txt:17` FIRST-GO line recording the absent study-door test | 2026-12-13 | tool (within 60d) |

Ten dated sources; tool sources S3, S4, S6, S7 and S10 are within 60 days
of the 2026-12-13 reference, measured sources S2, S5 and S9 are this run,
brief-stated S1 is this cycle, method source S8 within 2 years. No Sources
line above carries a date different from its column date: measurement
strings from re-runs live in F6 and CHECK, per the subject artefact's own
rank-2 rule. Hub seconds are brief tier B (S1); nothing hub-side was
re-measured in this clone and no number above rests on an invented
timestamp.

## Risks

- Every hub second is brief tier B; the bounds [357, 2142] s are arithmetic
  on stated seconds (SEEN 03:13:18Z, done 03:49:00Z) with the measured
  commits between them, not a hub replay. If a hub export disagrees with
  either endpoint, F3 and rules 1/3/6 must be re-issued, not patched.
- Row 2 (claim/pulse) is NIC for this seat: the 1241 s filed->SEEN leg
  mixes queue wait, claim reaction and build with no carrier to split it,
  and the 36.7% share in the legs table inherits that limit.
- The READY leg is bounded, not pointed (row 5): the [357, 2142] s bounds
  assume supervisor order SEEN <= READY <= landed commit; the measured
  branch-commit-before-SEEN inversion (F8a) proves cross-clock orderings
  in this batch are not guaranteed, so the bounds are conditional, and a
  hub READY second outside them would falsify the ordering assumption
  itself, not merely widen the interval.
- First-try (F4) rests on counted negatives in-clone plus a brief
  negative; the hub FIX-note stream is unpublished here, so a FIX that
  left no commit would be invisible to this audit — stated, not smoothed.
- The cohort reading (F5) is n=20 pooled inside one sweep plus two NIC
  exclusions; no twenty-two-row order or band claim is made —
  generalising "commits spread ~300 s into compressed flips" beyond this
  batch needs rule 1's export.
- The probe legs (F7) assume the brief's probe seconds are exact as
  stated; if either probe second is itself minute-rounded on the hub, the
  +129 s / +302 s legs degrade to bounds — the ordering (both probes after
  this flip) survives any rounding under 129 s, and does not survive a
  larger one.
- The landed commits precede their flips (F8c), so git mirror lag for the
  *hub note* is bounded only by the per-row sweep legs (189-422 s pooled);
  no tighter hub-lag claim is made.
- Other-open-row states (7 claimed READY remainder, fill23 mirror rows,
  BURST 404-mirror claims, scoped landed >=1192, open >=50 target) are
  brief tier B at cycle256.

## FILES

studies/git37-wave256-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave256-landing-1212.md`
  — red first (exit 2, no file, this run); green count carried on the READY
  note below (floor >= 5); re-measured after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave256-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Subject-artefact re-runs (detail in F6): brief CHECK and freshness on
  `studies/git37-wave252-landing-1212.md` at HEAD `1d13db1`, values in F6 —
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

READY: branch `burst/t_261213035721e7ad6a`; evidence commit: the first commit
that adds this file — its sha is recorded on the row note at READY time, never
inside this file (this seat's standing form, subject artefact READY section). One
new file: `studies/git37-wave256-landing-1212.md`.

CHECK output (measured 2026-12-13, re-run after this restatement): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave256-landing-1212.md`
= 39 (exit 0, floor >= 5, re-measured after this restatement);
freshness
`python3 tools/study_freshness_check.py studies/git37-wave256-landing-1212.md`
= exit 0, `dated=11 oldest=2026-12-13 reference=2026-12-13`; full suite `python3 -m pytest -q` counts:
`5093 passed, 4 skipped, 312 xfailed` (baseline at HEAD `1d13db1` before any
edit; final run carried on the RESULT line). `git status --porcelain` then shows
only this studies file added by this row plus the pre-existing unstaged
harness `opencode.json` edit, never staged; every commit this row made touches
this one studies file only.
