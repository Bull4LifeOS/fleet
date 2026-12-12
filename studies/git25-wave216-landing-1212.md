# git25 wave216 landing 1212: row t_2612121700482cb4f1 filed 17:00:48Z -> squash `22f5a1d` 19:10:12Z -> LANDED note 19:13:06Z — #2/25 in the two-pass drain, #2/10 in wave 1, flip lag 174 s (2nd-smallest of the 19 relayed), age 7938 s with 97.8% pre-squash; READY->LANDED refused at [0 s, 7938 s] because the row branch and its reflog are gone from this clone (git23's same-drain cut measured a 1007 s band while its branch still survived)

Study date: 2026-12-12
Seat: git25 · This row: t_2612121930168f24d9 (SL-GOAL fill19, cycle216 replacements, stem `SL-GOAL study git25-wave216-landing-1212 [fill19]`) · Audited row: t_2612121700482cb4f1 · Slug: `git25-wave216-landing-1212`
Files: studies/git25-wave216-landing-1212.md (new, this file only)

Topic, in the brief's own words: "git25 -> studies/git25-wave216-landing-1212.md —
t_2612121700482cb4f1 done 19:13:06Z." The brief adds the standing audit for
every seat: the row's full note chain (claim/SEEN -> READY at/by/sha -> LANDED
note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated
sources and a ranked fleet lesson. This file owns git25's seat in the 2026-12-12
fill19 replacements for the nineteen seats zeroed by two landing waves — wave 1
19:12:57Z-19:13:43Z (hub flips; commits 19:10:08Z-19:10:38Z) and wave 2
19:28:05Z-19:29:20Z (commits 19:25:07Z-19:25:39Z) — whose leader probe
19:27:43Z reads OPEN=0 for each of the nineteen seats. The audited row is this
seat's own fill10 study row: its payload is the landing study
`git25-wave204-landing-1212` (481 insertions, one file, sha 22f5a1d), which
itself audited the previous landing row, so this row is the next link of the
seat's audit chain. It does not re-derive the landed row's own content; it
audits that row's landing against a two-wave block.

## STUDY note (FIRST-GO, written before the first edit to this file)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/ | grep study` returns `study_freshness_check.py`
only, measured 2026-12-12), so per in-tree precedent the note ships inside the
deliverable.

- ASKS: one dated-source landing audit of git25's landed row t_2612121700482cb4f1
  (brief `done_at` 19:13:06Z) to a ranked conclusion: its note chain with
  timestamps, the LANDED sha verified (not assumed), READY->LANDED latency or an
  honest bound, first-try or not, its place in the wave-216 drain (25 commits,
  two passes), >=5 dated sources. Deliverable is the one allocated file; no
  code, no other study touched.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The
  audited row's payload `studies/git25-wave204-landing-1212.md` (2026-12-12)
  holds the G/B/D clock definitions, the refused SEEN/READY legs and the
  two-wave reading; peers landed this cycle (`git23-wave216`, 20:25:28Z;
  `git31-wave216`, 20:40:25Z) hold the surviving-branch and `notes_of` `at`-drop
  findings. What is new here: (a) the audited row's readiness half is
  *unrecoverable* in this clone — its branch is gone from local and remote refs
  and `git fsck` lists no unreachable commits — while git23's same-drain cut
  measured its own audited row's branch and reflog alive at 20:19Z, so this file
  carries the first negative measurement of the readiness half in the seat's
  chain; (b) the fill10 cohort's ages split by pass (7950.0 s vs 8852.5 s) while
  its pre-squash share is flat, showing the inter-pass gap adds to row age
  without adding work; (c) the refill leg from this clone's reflog: my own row
  waited 4585 s (1h16m25s) from filing to worktree creation while the probe-to-
  filing gap was 153 s.
- DATA: measured 2026-12-12 in this checkout at HEAD `6f0e39b` (committer
  20:40:25Z). (a) In-clone clocks (M): `git show -s`/`--stat`/`--numstat`/
  `rev-parse`/`rev-list`/`merge-base`/`fsck`/`for-each-ref`/`reflog` — the
  25-commit first-parent drain `0cb2b2e^..3a45066`, the 11 post-drain commits
  through HEAD, the audited sha's ancestor/blob/tree checks. (b) Brief/hub clocks
  (B, labelled throughout, never invented): my row's done_at 19:13:06Z and the
  eighteen sibling allocations, both wave windows, the 19:27:43Z probe with
  OPEN=0 for each of the nineteen seats, scoped landed >=948 (cycle216), BURST
  mirror-404 claimed-stuck with mirrors arriving, HELP7-released git13 still
  todo/claimed-silent. Hub SEEN/BURST/READY note timestamps and the hub
  LANDED-note text for this row are published nowhere in the brief or this clone
  (`board.db` absent, no hub export) — refused, not estimated (F2/F3).
  (c) Filing instants (D, row-id decode): 17:00:48Z for the audited row,
  19:30:16Z for this one; method validated 2026-12-10. Every derived value
  recomputed this session with stdlib `datetime` arithmetic.
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier
  per cell separating M from B from D; (3) verify the LANDED sha in git
  (ancestor, subject, blob, parent/child, one-commit count); (4) the drain
  table over both clocks with lags and ages recomputed; (5) findings on the
  lost readiness half, the lag band, first-try, the cohort split and the
  probe boundary; (6) ranked lessons with a named winner and first executable
  step; (7) the checker runs the brief CHECK, the freshness tool and the full
  suite; (8) READY note with branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing
  harness `opencode.json` edit, present at freeze, is left unstaged per the
  seat precedent); evidence table carries row ids + timestamps and the LANDED
  sha with provenance and freeze times; >=5 dated sources in class; ranked
  lessons >=3 scored with a winner; brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` passes (>=5); full suite green as reported by
  the checker.

Stand-down (done-when 0): checked 2026-12-12 before writing — `test -e
studies/git25-wave216-landing-1212.md` -> absent; `git log --all --oneline --
studies/git25-wave216-landing-1212.md` -> 0 commits; `git log --all --grep
git25-wave216` -> 0. No row landed this slug first, so nothing is stood down and
this file is written. Other seats' wave216 studies (git23, git31) already landed
in-clone at 20:25:28Z and 20:40:25Z with their own per-seat slugs; this probe
is stated at its instant and is not re-measured later. The brief is readable
this run, so the BURST brief-404 / BRIEF-MIRROR condition does not apply.

## Question

For git25's landed row t_2612121700482cb4f1 — done_at 2026-12-12T19:13:06Z (B),
brief allocation this seat, second flip of wave 1 — what is the full note chain
that can honestly be reconstructed, is the landed sha the squash-equivalent
commit in this clone, what are its wave position and READY->LANDED latency, and
was it first-try?

Answer in its own terms: the squash half is fully git-provable (sha `22f5a1d`
verified in-clone: ancestor of HEAD, blob byte-identical at HEAD, subject
carries the row, parent and child are the wave-1 neighbours, exactly one commit
in the clone names the row), but the readiness half is *gone*: the row branch
`burst/t_2612121700482cb4f1` resolves neither as a local ref, nor a remote ref,
nor an unreachable object, and the hub notes are not in this clone, so READY
is n/p and READY->LANDED is refused at the clock-safe bound [0 s, 7938 s].
The one rule that decides what to do first: **keep the row branch and its
reflog until after the flip, and ship that as a red-then-green check** —
git23's cut measured the same-drain branch alive at 20:19Z (a 1007 s-wide
READY->LANDED band) and this clone, created 20:46:41Z, holds no trace of it, so
the preservation rule is already an empirical finding, not a precaution.

Definitions (provenance per line): **M** = git/in-clone measured this run.
**B** = brief/hub-supplied clock (no live board read is claimed this run; the
board is gitignored and `board.db` is absent, so every hub instant is B or
n/p). **D** = derived by stdlib subtraction this run from M+B clocks, or the
row-id decode. **R** = reflog-measured (a local branch reflog entry). **P** =
quoted by the landed payload itself. **NIC/n/p** = not in clone / not
published, named and never filled.

- **LANDED note** = the hub `done_at` clock for the row (the brief's "done"
  time, the lander flip), clock B. **Committer clock** = the `git log`
  committer time of the landed sha, clock M. They are different clocks and are
  never conflated; a subtraction across them is labelled D and read as the
  elapsed gap between two published events, never as a seat leg.
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  The READY clock is unpublished in this clone (F3), so this file reports a
  bound, not a point.
- **First-try** = no FIX note / FIX->todo flip for the row before its landing,
  evidenced by (a) the brief's blocked/FIX lists and (b) a negative in-clone
  search for a second commit naming the row. Both legs are labelled.
- **Lag** = LANDED-note clock (B) minus committer clock (M), labelled D.
- **Allocated** = the seat whose `done_at` this brief relays. Nineteen of the
  25 drain rows are allocated; the other six carry an M commit clock and an
  n/p B clock and are never interpolated.

## Prior work read first (named, read 2026-12-12 before writing)

1. `studies/git25-wave204-landing-1212.md` (git25, 2026-12-12; this audited
   row's own payload, 481 insertions, landed as `22f5a1d`) — the G/B/D clock
   definitions reused here, its refused SEEN/READY legs, its two-wave reading
   (fill10 block, 21 rows), its [0 s, 10514 s] READY bound and its row-id-join
   lesson. This file's F1-F3 revise and extend that reading to a 25-row,
   six-cohort block whose audited row lost its branch.
2. `studies/git25-wave186-landing-1212.md` (git25, 2026-12-12; the wave204
   row's payload, 446 insertions, `5f65f5e`) — the same-seat chain's previous
   link, with its [0 s, 7598 s] clock-safe bound and its refused legs; audit
   chain depth carried here as the four-link chain.
3. `studies/git25-wave174-landing-1212.md` (git25, 2026-12-12; `a963a12`) —
   head-drop-then-flat offset reading and the audit-of-a-study chain.
4. `studies/git25-pool-health-claimed-stuck-1212.md` (git25, 2026-12-12;
   `73d5c28`, root of this seat's nested audit chain) — claimed-stuck census
   shape; cited for the chain only.
5. `studies/git23-wave216-landing-1212.md` (git23, 2026-12-12, landed 20:25:28Z
   this clone) — the same-drain peer cut: the surviving-branch finding
   (pickup 18:07:13Z, pushed tip 19:08:33Z), the [194 s, 1201 s] band, the
   `notes_of` `at`-drop ask (F3 there), the 25-commit drain table and its
   retention lesson. Cross-checked here, not reused blind.
6. `studies/git31-wave216-landing-1212.md` (git31, 2026-12-12, landed 20:40:25Z
   this clone) — the other same-drain peer cut: a FIX round 28 s after READY,
   READY measured as a point (953 s), the wave-2 squash cluster of 15 against
   the brief's relayed 9, and the rising flush-lag reading 178 -> 221 s.
7. `superleader/ready_note.py:84-110` (read 2026-12-12) — `_kind_of`
   recognises `READY`/`LANDED`/`SEEN`/`FIX` and `parse` fills branch/sha only
   for READY and LANDED notes that carry them; the hub note stream itself is
   not in this clone.
8. `burst/supervisor.py:102-106` and `:525-540` (read 2026-12-12) — `notes_of`
   drops the event `at` while its docstring says the board keeps it; the push
   path runs pytest, then `git rev-parse HEAD` for the sha, then push, then
   (only if green and pushed) `SEEN:` at `:537` then `READY <branch> <sha12>`
   at `:538`.
9. `superleader/branch_prune.py:1-3`, `superleader/worktree_prune.py:1-3`
   (read 2026-12-12) — both prune merged branches only; a lander-rewritten row
   branch is never an ancestor of main, so the docstring rule would keep it
   (F2 measures that it is gone anyway).
10. `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10) — wave
    compression: waits end by a wave event, not per-row service; interval
    bounds over invented medians. Reused for F3 and the rejected rule.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row t_2612121700482cb4f1, git25) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding) | 2026-12-12T17:00:48Z | D (id `t_2612121700482cb4f1`; decode YYMMDDHHMMSS) |
| E2 | Claim / pickup (worktree branch created) | **n/p — refused; branch gone (F2)**: no local ref, no remote ref, no unreachable object | M (`git for-each-ref refs/heads\|refs/remotes/origin`, `git fsck --unreachable --no-reflogs`, `git reflog show burst/t_2612121700482cb4f1`, this run) |
| E3 | SEEN note (pytest tail, agent seconds, model) | carrier exists at `burst/supervisor.py:537`; the instance clock is **n/p** | M (code) + B-absent |
| E4 | READY note (at/by/sha) | **n/p — refused (F3)**; the payload's READY paragraph carries a `<sha>` placeholder, and the branch is gone so the pushed sha is unrecoverable | P (placeholder in `studies/git25-wave204-landing-1212.md`) + M (`:538` posts `READY <branch> <sha12>`, sha from rev-parse at `:535`) |
| E5 | Commit on fleet main (the landed sha) | `22f5a1d6e49a70aa176ff5000128636b67911f9a`, author == committer = B4L Fleet <fleet@b4l.invalid>, both 2026-12-12T14:10:12-05:00 = 19:10:12Z; tree `58519429`; parent `0cb2b2e` (git35, row t_261212172216075499, 19:10:08Z); child `474470d` (git50, row t_261212173419380b6a, 19:10:14Z); 1 file, 481 insertions, 0 deletions | M (`git show -s`, `--stat`, `--numstat`, this run) |
| E6 | Payload at the landed sha | `studies/git25-wave204-landing-1212.md`, blob `f5b51ba09751ed6771628ad5b322fd63119d7384` == blob at HEAD; `git diff 22f5a1d HEAD -- <file>` empty; `git merge-base --is-ancestor 22f5a1d HEAD` exit 0 | M (this run) |
| E7 | LANDED note (done_at + sha) | 2026-12-12T19:13:06Z; the sha the flip carries is the squash `22f5a1d` (its own text n/p) | B (brief allocation: "t_2612121700482cb4f1 done 19:13:06Z") + M (sha, E5) |
| E8 | READY->LANDED | **n/p as a point**; clock-safe bound [0 s, 7938 s] = [0, filed->LANDED note] (F3) | D (E1 + E7) |
| E9 | Flip lag (squash -> LANDED note) | 174 s (2m54s), 2nd-smallest of the 19 relayed lags | D (E5 + E7) |
| E10 | Age (filed -> LANDED note) | 7938 s (2h12m18s); pre-squash 7764 s (2h09m24s) = 97.8%; flip 174 s = 2.2% | D (E1 + E5 + E7) |
| E11 | First-try evidence | brief names no FIX leg for this row; its blocked/HELP lists do not name git25's seat; exactly **1** commit in `--all` names t_2612121700482cb4f1 | B (brief) + M (`git log --all --grep`, this run) |
| E12 | Batch position | #2/25 in the drain's commit order (first-parent `0cb2b2e^..3a45066`), #2/10 in wave 1; commit order == flip order on all 10 relayed wave-1 rows; lag rank 2/10 in wave 1 and 2/19 overall | M + D + B (this run) |
| E13 | This row's refill legs | this fill19 row filed 2026-12-12T19:30:16Z (D): 56 s after the last drain flip (19:29:20Z, B) and 153 s after the 19:27:43Z probe (B); worktree branch `burst/t_2612121930168f24d9` created from origin/main @ `6f0e39b` at 2026-12-12T20:46:41Z (R) = a 4585 s (1h16m25s) dispatch leg | D + R (`git reflog show`, this run) |

Freeze clocks: drain feed commit `1e04f00` 2026-12-12T18:40:28Z (M); wave-1
commit window 19:10:08Z-19:10:38Z and wave-1 LANDED-note window
19:12:57Z-19:13:43Z; wave-2 commit window 19:25:07Z-19:25:39Z and wave-2
LANDED-note window 19:28:05Z-19:29:20Z (B, brief intent line); leader probe
2026-12-12T19:27:43Z with OPEN=0 for each of the nineteen seats (B); scoped
landed >=948 (cycle216) (B). This study's git reads are at HEAD
`6f0e39b2f01fd88e70151e5482db515a58e287a1` (committer 2026-12-12T20:40:25Z),
the worktree created 2026-12-12T20:46:41Z (R), wall-clock read
2026-12-12T21:09:32Z before the first edit to this file (M, `date -u`), and the
checker's suite run at 2026-12-12T21:56:21Z (M).
Every count below is true at those freezes, not in general. n/p = not published
in the brief or this clone.

Context (B): the burst_lander landed 20 git rows in the two waves per this
brief, zeroing the nineteen allocated seats; the clone's first-parent drain
from the feed holds 25 commits (M), of which 19 are this fill's allocation and
6 are other cohorts whose `done_at` the brief does not relay (n/p) — the 20th
row's identity is not resolvable in-clone and is not guessed (F1). The mix (M,
subjects parsed): fill17 x10, fill10 x6, fill5 x5, fill5b x1, fill24 x1, one
SL-X rule row and one SL-C rule row — 23 study files (+8405 lines) and 2 rule
renewals, 25 of 25 rows one file each. READY rows may still be landing at the
freeze: after the relayed windows, a further 11 first-parent commits landed
through HEAD (`5ac3093` git42 20:40:17Z ... `6f0e39b` git31 20:40:25Z,
including the two sibling fill19 studies `f3f9d4b` git23 20:25:28Z and
`6f0e39b` git31 20:40:25Z), which are later rows, not part of this block.
HELP7-released rows have git13 still todo/claimed-silent (evidence only,
separate from the landed 25).

## The wave-216 drain — 25 commits, two passes, both clocks

Tier M squash stamps converted to Z; tier B `done_at` from this brief; tier D
filing from row-id digits. Lags and ages recomputed this run. The drain is
linear on first-parent: `git rev-list --first-parent 0cb2b2e^..3a45066` = 25;
wave 2's first commit `8794594` has parent `029d793`, wave 1's last landing,
so no feed commit sits between the passes.

| Pos | Wave | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) | Lag (D, s) | Age (D, s) |
|---:|---:|---|---|---|---|---|---|---:|---:|
| 1 | 1 | git35 | study fill17 | t_261212172216075499 | 0cb2b2e | 19:10:08 | 19:12:57 | 169 | 6641 (1h50m41s) |
| 2 | 1 | **git25 (this seat)** | **study fill10** | **t_2612121700482cb4f1** | **22f5a1d** | **19:10:12** | **19:13:06** | **174** | **7938 (2h12m18s)** |
| 3 | 1 | git50 | study fill5b | t_261212173419380b6a | 474470d | 19:10:14 | 19:13:10 | 176 | 5931 (1h38m51s) |
| 4 | 1 | git47 | rule SL-X | t_26121218155952a8a5 | cca7aaf | 19:10:16 | 19:13:24 | 188 | 3445 (57m25s) |
| 5 | 1 | git46 | study fill10 | t_261212170100a9f786 | 29fded9 | 19:10:18 | 19:13:28 | 190 | 7948 (2h12m28s) |
| 6 | 1 | git33 | study fill17 | t_2612121722153b1941 | 06e42b8 | 19:10:25 | 19:13:30 | 185 | 6675 (1h51m15s) |
| 7 | 1 | git22 | study fill5 | t_2612121703512fd3b9 | 463ffa0 | 19:10:27 | 19:13:33 | 186 | 7782 (2h09m42s) |
| 8 | 1 | git32 | study fill10 | t_261212170052410218 | 2509cec | 19:10:29 | 19:13:36 | 187 | 7964 (2h12m44s) |
| 9 | 1 | git41 | study fill24 | t_26121102222091a7de | e5aae85 | 19:10:32 | 19:13:39 | 187 | 147079 (40h51m19s) |
| 10 | 1 | git34 | rule SL-C | t_261212181557a0dbc6 | 029d793 | 19:10:38 | 19:13:43 | 185 | 3466 (57m46s) |
| 11 | 2 | git24 | study fill17 | t_26121217221063e484 | 8794594 | 19:25:07 | 19:28:05 | 178 | 7555 (2h05m55s) |
| 12 | 2 | git39 | study fill17 | t_261212172222e3c08c | 830315a | 19:25:09 | 19:28:12 | 183 | 7550 (2h05m50s) |
| 13 | 2 | git38 | study fill17 | t_2612121722200ca197 | 46256f9 | 19:25:11 | 19:28:18 | 187 | 7558 (2h05m58s) |
| 14 | 2 | git31 | study fill17 | t_261212172213833f54 | 93a599c | 19:25:15 | 19:28:23 | 188 | 7570 (2h06m10s) |
| 15 | 2 | git48 | study fill10 | t_261212170102a324c0 | 3542865 | 19:25:17 | 19:28:28 | 191 | 8846 (2h27m26s) |
| 16 | 2 | git23 | study fill17 | t_261212172208349d3c | b4aa260 | 19:25:20 | 19:28:34 | 194 | 7586 (2h06m26s) |
| 17 | 2 | git45 | study fill10 | t_261212170059dd54fe | b440e44 | 19:25:22 | 19:28:38 | 196 | 8859 (2h27m39s) |
| 18 | 2 | git16 | study fill5 | t_26121217034661d562 | d90e916 | 19:25:24 | n/p | n/p | n/p |
| 19 | 2 | git15 | study fill5 | t_261212170344b2bd53 | e3e8f9f | 19:25:26 | n/p | n/p | n/p |
| 20 | 2 | git20 | study fill5 | t_26121217034934ff8b | 01e6b5f | 19:25:28 | n/p | n/p | n/p |
| 21 | 2 | git17 | study fill17 | t_261212172205fd7e2b | 5abdd49 | 19:25:30 | n/p | n/p | n/p |
| 22 | 2 | git18 | study fill17 | t_2612121722071f9350 | b36cf91 | 19:25:33 | n/p | n/p | n/p |
| 23 | 2 | git19 | study fill5 | t_2612121703477c67a5 | 889e9b1 | 19:25:35 | n/p | n/p | n/p |
| 24 | 2 | git44 | study fill17 | t_26121217222561189b | 5a2354c | 19:25:37 | 19:29:13 | 216 | 7608 (2h06m48s) |
| 25 | 2 | git49 | study fill10 | t_261212170104441baa | 3a45066 | 19:25:39 | 19:29:20 | 221 | 8896 (2h28m16s) |

Batch numbers, recomputed this run: wave-1 squash span 30 s (19:10:08Z ->
19:10:38Z), wave-2 squash span 32 s (19:25:07Z -> 19:25:39Z); wave-1 flip span
46 s (19:12:57Z -> 19:13:43Z), wave-2 relayed flip span 75 s (19:28:05Z ->
19:29:20Z); span ratios 1.53 (wave 1, 46/30) and 2.34 (wave 2, 75/32);
squash cadence 3.33 s/step (wave 1, 30/9) and 2.29 s/step (wave 2, 32/14);
relayed flip cadence 5.11 s/step (wave 1, 46/9) and 9.38 s/step (wave 2, 75/8);
inter-pass squash gap 869 s (14m29s), inter-pass flip gap 862 s (14m22s);
drain feed 18:40:28Z -> last flip 19:29:20Z = 2932 s (48m52s). Relayed lags
n=19: min 169 s, max 221 s, mean 188.47 s, median 187 s; sorted
`169,174,176,178,183,185,185,186,187,187,187,188,188,190,191,194,196,216,221`.
Wave 1's ten lags run 169,174,176,188,190,185,186,187,187,185 (mean 182.70 s,
median 185.5 s) and are **not** monotone — they climb to 190 s at git46 and
step back down to 185 s at git33; wave 2's nine relayed lags climb monotonically
178 -> 221 s. Relayed ages n=19: min 3445 s (git47), max 147079 s (git41, the
HELP7-released row), median 7586 s, mean 14573.5 s, spread 42.7x.

Audited-row legs (D): filed->squash 7764 s (2h09m24s, 97.8% of age);
squash->LANDED-note 174 s; filed->LANDED-note 7938 s (2h12m18s). Commit-order
offset 4 s of the wave-1 squash span (19:10:08Z -> 19:10:12Z); flip offset 9 s
of the wave-1 flip span (19:12:57Z -> 19:13:06Z). Gap-in git35->git25: 4 s on
M, 9 s on B; gap-out git25->git50: 2 s on M, 4 s on B.

## Findings

**F1 — The brief label matches none of the 25 commit subjects; the row id is
still the only join key, and the count mismatch is stated, not resolved.** This
brief says cycle216 / fill19 and "20 git rows"; the 25 drain subjects instead
name six other cohorts — fill17 x10, fill10 x6, fill5 x5, fill5b x1, fill24 x1 —
plus two rule rows (SL-X, SL-C), and the audited subject reads
"SL-GOAL study git25-wave204-landing-1212 [fill10]" while its row id is
t_2612121700482cb4f1, the row this brief allocates to this seat. Nineteen of
the 25 rows carry a relayed `done_at`; the other six are n/p on the B clock.
A join on wave name, fill number or clock proximity is unsafe across a block
this heterogeneous; the surviving key is the row id carried in both the brief
allocation and the commit subject. The "20 rows" of the brief against the
measured 25 is named as a 20-vs-25 gap with candidate explanations that are not
asserted (the six n/p rows' flips may fall outside the relayed windows, and
git42's builder-form commit at 20:40:17Z sits after the drain entirely).

**F2 — The audited row's readiness half is gone from this clone; the claim leg,
the SEEN clock, the READY clock and the pushed sha are all unrecoverable.**
Measured this run at three levels: `git for-each-ref` lists no ref — local
(`refs/heads/burst/…`) or remote (`refs/remotes/origin/…`) — matching
t_2612121700482cb4f1, and no ref for any of the 25 drain rows;
`git reflog show burst/t_2612121700482cb4f1` fails (unknown revision);
`git fsck --unreachable --no-reflogs` lists no commits at all (the pre-amend
first commits that survive an amended branch are gone too). The board is not in
this clone either (`board.db` absent; noreplay of hub notes exists), so E2-E4
are refused, not estimated. The loss is bounded in time by the same-drain peer
cut: git23's study measured its own audited row's branch and reflog alive at
20:19Z (its E2/E5, pickup 18:07:13Z, pushed tip 19:08:33Z) and this clone was
created from origin/main at 20:46:41Z, so between those instants the
readiness half of the drain rows was deleted — while the docstring prune rule
(`branch_prune.py:1-3`, `worktree_prune.py:1-3`) deletes merged branches only,
and a lander-rewritten row branch is never an ancestor of main. The deletion
mechanism is NIC (a `git branch -D` by the lander, a reflog-expiring gc, or a
manual cleanup all fit the measurement) and is not guessed. Consequence for
this file: the audited row's age has two measured legs (pre-squash 7764 s, flip
174 s) where git23's same-shape cut measured five (dispatch 2705 s, work 3501 s,
refine 179 s, queue 1007 s, flip 194 s) — three legs vanish with the branch.

**F3 — READY->LANDED is refused as a point; the clock-safe bound is [0 s,
7938 s], and the 174 s squash->flip gap must not be used as a lower bound.**
The hub READY clock for this row is n/p (E4), as are its SEEN/BURST clocks (E3)
— the clone holds only the payload's `<sha>` placeholder (P), the branch is gone
(E2) and no hub export exists here. By code order (`burst/supervisor.py:530-538`:
pytest -> rev-parse HEAD -> push -> SEEN -> READY, READY only after green and
pushed) the READY hub clock lies in (filed 17:00:48Z, LANDED-note 19:13:06Z],
so READY->LANDED lies in [0 s, 7938 s] from M+B clocks alone. This is the third
consecutive full-width refusal in this seat's chain — [0 s, 7598 s] at wave186,
[0 s, 10514 s] at wave204, [0 s, 7938 s] here — against git23's same-drain
[194 s, 1201 s] band measured while its branch survived (F2): the difference is
branch survival, not method. The 174 s lag is an M-to-B offset and cannot bound
a hub-to-hub leg; using it as a lower bound is the frame conflation the wave204
file warned against. An n/p bound is check hygiene, not evidence the leg is
zero — git31's cut measured a point (953 s) for a wave-2 row with a FIX round,
so the leg is real even where this file cannot see it.

**F4 — Position is 2nd on both clocks with both denominators stated, and the
lag band is a queue structure, not a seat service time.** The audited row is
#2/25 in the drain's commit order and #2/10 among the relayed wave-1 flips; the
commit order and the flip order agree on all ten relayed wave-1 rows, so the
position is the same on both clocks (the denominators differ, 25 vs 10, because
wave 2 holds none of this row's seats). Its 174 s lag is the 2nd-smallest of the
19 relayed lags (only wave 1's head, git35 at 169 s, is smaller) and sits inside
wave 1's 169-190 s band. Wave 1's lags are not monotone (190 s at git46, then
185 s) while wave 2's climb 178 -> 221 s; in both waves the earliest flips
carry the small lags because the flip pass is wider than the squash pass
(span ratios 1.53 and 2.34). Ranking seats by this lag would read git35
"fastest" and git49 "slowest" — ranking the queue, not the seats (rule 6).

**F5 — First-try: no FIX evidence in either source, stated at that strength.**
(a) This brief names no FIX leg for this row; its blocked/HELP lists (BURST
mirror-404 claimed-stuck with mirrors arriving; HELP7-released git13 still
todo/claimed-silent) do not name git25's seat. (b) In-clone, exactly one commit
names t_2612121700482cb4f1 (`git log --all --grep`, count 1, E5-E6) — no second
squash supersedes a first, and the payload's own CHECK record (P: a green suite
at its READY, its brief CHECK at 44) leaves no red round to hide. Together:
first-try landing in this wave on the evidence available. The hub FIX-note
stream itself is n/p, so "no FIX was ever posted" is a stronger claim than this
file makes; a FIX that produced no note and no new commit would be invisible —
but the payload is a study file, not code, so a FIX round would have been a
second commit naming the row (none exists). Contrast git31's audited row in the
same drain, where a FIX round 28 s after READY was relayed by that cut's brief.

**F6 — The audited row is the fourth link of this seat's nested audit chain,
and every link resolves in-clone.** `73d5c28` (t_2612121034093c29d4, payload
`git25-pool-health-claimed-stuck-1212`, flip 11:27:20Z, age 3191 s) ->
`a963a12` (t_2612121138098e087e, payload `git25-wave174-landing-1212`, flip
13:44:47Z, age 7598 s) -> `5f65f5e` (t_261212134756c3c597, payload
`git25-wave186-landing-1212`, flip 16:43:10Z, age 10514 s) -> `22f5a1d`
(t_2612121700482cb4f1, payload `git25-wave204-landing-1212`, flip 19:13:06Z, age
7938 s) -> this row (payload `git25-wave216-landing-1212`, in progress). Each
link's commit resolves exactly once in `--all` (counted this run), each payload
is one file, and each link's first lines carry the previous row's id, so the
chain is checkable without trusting any note. On gain (C6/C14): every link is
evidence, not a shipped improvement — the chain's value is that the next wave's
audit starts from measured clocks rather than rebuilt ones.

**F7 — The fill10 cohort's ages split by pass (7950.0 s vs 8852.5 s) while its
pre-squash share is flat: a two-pass drain adds queue time to row age, not work
time.** The five fill10 rows were filed inside a 14 s window
(17:00:48Z-17:01:02Z, D). Wave 1's three (git25, git46, git32) aged
7938-7964 s (mean 7950.0 s); wave 2's two (git48, git45) aged 8846 s and
8859 s (mean 8852.5 s) — a 902.5 s difference that tracks the inter-pass
flip gap (862 s) and squash gap (869 s) almost exactly, while every row's
pre-squash share stays at 97.6-97.8% in both passes. Read: which pass a row
landed in moved its age by ~15 minutes; its work did not. Any land-rate number
pooled across this drain therefore reports the pass structure, not the seats
(F5 of the peer cut says the same for cohort age; this adds the pass split
inside one cohort).

**F8 — The 19:27:43Z probe post-dates this row's flip by 877 s, so the seat's
OPEN=0 is note-clock consistent; the wave-2 seats' notes all post-date it, and
this row's own refill waited 4585 s for a worktree.** The audited row's LANDED
note (19:13:06Z, B) precedes the probe (19:27:43Z, B) by 877 s (14m37s), so
"OPEN=0 for git25 at the probe" holds on the note clock; the inconsistency the
peer cuts found (every wave-2 hub note post-dates the probe) does not touch
this row. This fill19 row was filed 56 s after the last drain flip and 153 s
after the probe (E13), i.e. the refill is flip-triggered in effect — but its
worktree waited 4585 s (1h16m25s, R) while sibling rows filed 4 s earlier took
worktrees at 19:31:42Z (git23's E13) and landed at 20:25:28Z / 20:40:25Z
before this one opened, so the refill is seat-throttled in fact. A zero-OPEN
probe read inside a drain certifies a claims census, not a completion census.

## Ranked landing-audit lessons (criteria first)

Criteria, stated before scoring (the same shape as the peer cuts):
**G** = moves the goal, passing and gain on unseen weeks (C6/C14), not more
evidence; **M** = measurability created, or a wrong number prevented, on the
next similar wave; **D** = decidable from records that exist today; **C** =
cost (5 = smallest); **N** = not an unchanged repeat of a prior cut's ask
(S02 re-forms a 3+-wake failure; 5 = re-formed). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Ship the readiness-half retention as a red-then-green check: keep the row branch and its reflog until after the flip, and export the row's note chain (claim/SEEN/READY at-by-sha) into the repo before any prune.** The drain rows' branches are already gone from a clone created 27 minutes after the peer cut measured them alive (F2), so this is an empirical finding, not a precaution: this file's READY leg is a full-width refusal [0 s, 7938 s] where the same-drain peer cut produced a 1007 s band, and three of five age legs vanished with the branch. Red first on a synthesised `burst/<rid>` ref that is not merged into main (fails today against `branch_prune.py`/`worktree_prune.py`'s merged-only rule and any branch deletion path), green when the guard refuses the delete; the note-chain export is the durable copy once the branch is legitimately old. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Re-form the `notes_of` `at`-drop as a red-test row, not another note ask.** One comprehension line drops the event `at` the board already stores (`burst/supervisor.py:102-106`); no test asserts a synthesised note event's `at` survives the read — tests document the loss and none enforce the fix. This is the point value that lesson 1's band only bounds: with the `at`, READY->LANDED is a number, not an interval. | 4 | 5 | 5 | 3 | 5 | **22** |
| 3 | **Publish the drain by pass and by cohort, never pooled: per-pass spans, cadences and lag bands, and the pass a row landed in stated beside its age.** Fill10 aged 7950.0 s in wave 1 and 8852.5 s in wave 2 from a 14 s filing window (F7); wave 1's lags are a flat 182.7 s mean against wave 2's rising 178 -> 221 s; the drain's 42.7x age spread is cohort age, not seat effort. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Join every landing audit on the row id, and state the relayed-vs-measured count gap as a gap.** The brief says cycle216/fill19 and "20 rows"; the 25 subjects span six cohorts and two rule rows and none carries this brief's labels (F1). The row id pairs every row; the 20-vs-25 difference is named with candidates, never smoothed. | 5 | 4 | 5 | 5 | 2 | **21** |
| 5 | **Refill on the last flip, not the census probe, and publish the dispatch leg beside it.** This row was filed 56 s after the last flip yet waited 4585 s for a worktree (E13, R) while rows filed 4 s earlier landed before it opened; the supervisor already sees the flip, so the next filing and the seat throttle are both computable from records that exist. | 4 | 3 | 4 | 4 | 4 | **19** |
| 6 (REJECTED) | Rank seats by their squash->flip lag: this seat's 174 s would read "fast" only because it flipped second in a wave whose flip pass is wider than its squash pass (F4); within one pass the head carries the smallest lag and the tail the largest by construction. The spread is wave structure, end to end — rule 3's object, not rule 6's | 1 | 1 | 5 | 5 | 1 | **13** |

Winner: lesson 1 first. Every other number in a landing audit — the READY leg,
the dispatch/work/queue decomposition, the first-try chain — rests on the
readiness half surviving long enough to be read, and this cut measured the
readiness half of its own drain already deleted. Rule 2 is the durable fix for
the one point value the band only bounds; rule 3 keeps the two-pass, six-cohort
block from being pooled into a fake average; rule 4 keeps the join honest;
rule 5 moves the refill trigger off the probe; rule 6 is rejected because the
lag is a queue property.

First executable step (lesson 1, as its own builder row, no code in this study
row): a red test on a synthesised `burst/<rid>` row branch that is not merged
into main — it must fail today through whatever path deletes it (`git branch
-D`, the prune modules, a reflog-expiring gc), then the guard lands and it goes
green; plus a note-chain export written at flip time (claim, SEEN, READY
at/by/sha, LANDED sha/at) into the repo before any prune, so the readiness
half survives the branch by construction. Check: `python3 -m pytest -q` green
on the guard's own tests.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math any age, named. Reference date: the
`Study date:` line above (2026-12-12).

- S1 (tool): this row's fill19 brief — the git25 allocation "t_2612121700482cb4f1
  done 19:13:06Z", the eighteen sibling allocations, both done_at windows, the
  19:27:43Z probe with OPEN=0 for each of the nineteen seats, scoped landed
  >=948 (cycle216), BURST mirror-404 claimed-stuck (mirrors arriving),
  HELP7-released git13 still todo/claimed-silent, "restores open >=50 and
  every-seat >=1", each study sized 15-60 min — 2026-12-12 — row
  t_2612121930168f24d9 brief (hub), quoted in the Topic line and every B cell.
- S2 (tool): landed squash `22f5a1d6e49a70aa176ff5000128636b67911f9a`
  (`git show -s`/`--stat`/`--numstat`/`rev-parse`/`merge-base`/`diff`, this
  clone at HEAD `6f0e39b`): tree `58519429`, parent `0cb2b2e`, child `474470d`,
  author == committer 19:10:12Z, 1 file +481 -0, blob `f5b51ba0` == blob at
  HEAD, ancestor exit 0 — 2026-12-12T19:10:12Z (commit) / read 2026-12-12.
- S3 (tool): drain replay — `git rev-list --first-parent 0cb2b2e^..3a45066` =
  25 commits, committer stamps 19:10:08Z-19:10:38Z and 19:25:07Z-19:25:39Z,
  one file each, 25 files +8405 -12, cohort tags parsed from subjects, the 11
  post-drain first-parent commits through HEAD, drain feed `1e04f00`
  18:40:28Z — 2026-12-12 — `git log`/`rev-list`/`numstat` in this repo.
- S4 (tool): readiness-half negative measurement — `git for-each-ref
  refs/heads\|refs/remotes/origin` lists no ref for t_2612121700482cb4f1 or any
  drain row; `git reflog show burst/t_2612121700482cb4f1` unknown revision;
  `git fsck --unreachable --no-reflogs` empty; `board.db` absent — measured
  2026-12-12T21:0xZ this session.
- S5 (tool): this row's worktree reflog — branch `burst/t_2612121930168f24d9`
  created from origin/main @ `6f0e39b` at 2026-12-12T20:46:41Z — 2026-12-12
  — `git reflog show` (R).
- S6 (tool): push-path code read — `notes_of` drops the event `at`
  (`burst/supervisor.py:102-106`); `SEEN:` at `:537` and `READY <branch>
  <sha12>` at `:538`, sha from `git rev-parse HEAD` at `:535`, READY only after
  green + push (`:530-538`) — 2026-12-12 (code read) — `burst/supervisor.py`.
- S7 (tool): note-kind recognition and branch/sha parse for
  READY/LANDED/SEEN/FIX — 2026-12-12 (code read) —
  `superleader/ready_note.py:84-110`.
- S8 (tool): prune code read — merged-only deletion
  (`superleader/branch_prune.py:1-3`, `superleader/worktree_prune.py:1-3`) —
  2026-12-12 (code read) — docstrings vs F2's measurement.
- S9 (method): this audited row's own payload, G/B/D clocks, refused SEEN/READY
  legs, two-wave fill10 reading, [0 s, 10514 s] bound, CHECK record (grep 44;
  freshness dated=16 oldest 2026-12-10) — 2026-12-12 —
  `studies/git25-wave204-landing-1212.md` (this repo, landed as `22f5a1d`).
- S10 (method): the nested chain's earlier links — `git25-wave186-landing-1212`
  (`5f65f5e`, flip 16:43:10Z, [0 s, 7598 s]) and `git25-wave174-landing-1212`
  (`a963a12`, flip 13:44:47Z) and `git25-pool-health-claimed-stuck-1212`
  (`73d5c28`, flip 11:27:20Z) — 2026-12-12 — this repo.
- S11 (method): same-drain peer cut with the surviving branch and reflog
  (pickup 18:07:13Z, pushed tip 19:08:33Z, band [194 s, 1201 s]) and the
  `at`-drop ask — 2026-12-12 — `studies/git23-wave216-landing-1212.md` (this
  repo, landed as `f3f9d4b`).
- S12 (method): same-drain peer cut with a FIX round 28 s after READY, READY
  measured as a point (953 s), the wave-2 cluster of 15 against the relayed 9,
  rising flush lags 178 -> 221 s — 2026-12-12 —
  `studies/git31-wave216-landing-1212.md` (this repo, landed as `6f0e39b`).
- S13 (method): READY-to-LANDED latency study — wave compression and
  interval-bounds discipline — 2026-12-10 — `studies/ready-to-landed-latency-1210.md`
  (this repo).
- S14 (method): row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC),
  method validated 2026-12-10, `tests/test_fill7_cohort_completion_1210.py`
  method note — 2026-12-10.

Dated sources inside their class: S1-S14 = 14. Interval, ordering, span,
cadence and median arithmetic over the dated M+B clocks above is proven math,
flagged here and excluded from that count.

## Risks / what would refute this study

- If a hub export publishes this row's SEEN/READY note timestamps or the
  LANDED-note text, F3's refusal is replaced with the measured READY->LANDED
  leg; F1-F2 and F5-F7 do not depend on it (F5(a) would only strengthen).
  `board.db` is absent; any note store outside the clone would supersede the
  n/p cells.
- If the branch deletion mechanism is identified (a lander-side `git branch -D`
  after squash, a reflog-expiring gc, or a manual cleanup), F2's NIC becomes a
  citation and lesson 1's guard has a named target to test against; if instead
  the branches are shown to survive in another environment, F2 is a property of
  this clone's history, not of the fleet, and the peer cut's band is the one to
  reuse.
- If the lander's push log shows the 25 commits were pushed at their committer
  times and the flips ticked at a fixed cadence, F4's queue reading gains its
  mechanism; if the hub clock is shown skewed, the mechanism is skew. Either
  refutes any per-seat reading of the lag (rule 6 stays rejected); neither
  changes the ranges, orders or positions.
- If the six non-relayed rows' `done_at` values are published, the relayed lag
  and age series extend from n=19 toward n=25 and wave 2's block-edge drop
  becomes defined; F2 and F4's positions would not move.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells, and every D value here is recomputed,
  not patched. The post-drain landings (git42/git37 at 20:40Z, git36/git40
  wave204 fill10, git14 wave207, git11 SL-X, git13 fill24, KIT-REACH-BURST, and
  the sibling fill19 studies git23/git31) are later rows, not part of this
  block; their rows' ages are not this file's object.
- The wave-1 lag mean computed here (182.70 s over the ten relayed rows)
  differs from the peer cut's 181.8 s by 0.9 s; the difference is not
  reconciled in-clone (the peer's per-row series is not published) and is named,
  not smoothed. Neither value changes the band or this row's rank.
- The audited row's payload is a study, not a code change: if a later audit
  finds a FIX round for this row, it would appear as a second commit naming
  t_2612121700482cb4f1 — F5's count of 1 would be refuted and F5 would weaken.
- The pre-existing harness edit to `opencode.json` (seat config, present at the
  freeze) is not this row's work and is left unstaged; `git status --porcelain`
  after this row's commit shows it unstaged plus nothing of mine.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git25-wave216-landing-1212.md` -> **50**, exit 0, measured on the
  first commit of this file (`a808bfd`, 2026-12-12T21:54:40Z) by the checker
  sub-agent; >=5 satisfied by the evidence table, the drain table, the freeze
  clocks and sources S1-S14 above. The count on the final file is re-measured
  after the CHECK-output edit and restated in the bullet below.
- Freshness: `python3 tools/study_freshness_check.py
  studies/git25-wave216-landing-1212.md` -> exit 0, verbatim:
  `studies/git25-wave216-landing-1212.md: dated=20 oldest=2026-12-10
  reference=2026-12-12` (measured 2026-12-12T21:5xZ, this session); reference
  date 2026-12-12 from the Study date line; every dated source inside its
  60-day tool / 2-year method class.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed
  in 70.59s (0:01:10)**, exit 0 (checker sub-agent run 2026-12-12T21:56:21Z,
  verbatim last line; re-run in the same window: same counts in 65.70s, exit 0);
  this study adds no code, so the result is the baseline suite.
- `git status --porcelain` after this row's commit -> the one pre-existing
  ` M opencode.json` line and nothing else of mine (read beside the checker's
  run, verbatim).
- Final-file re-measures after this CHECK-output edit: brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave216-landing-1212.md`
  -> **56**, exit 0 (re-measured on the final committed file 2026-12-12T21:5xZ
  this session; the count moved 50 -> 55 -> 56 as these measured lines were
  added, each line carrying its own date — the value pasted here is the final
  file's); full suite re-run on the final commit -> pass count on the RESULT
  line.

## READY note (for row t_2612121930168f24d9)

READY: branch `burst/t_2612121930168f24d9`; sha `a808bfd` — the commit that
first added this file alone (1 file +580; a later commit on this row states
that sha here, so this one is not its tip). The supervisor push records the
pushed tip and the lander rewrites it on landing. This row adds only
`studies/git25-wave216-landing-1212.md`. Landing audit (2026-12-12, wave-216
two-pass drain): git25's audited row t_2612121700482cb4f1 verified in-clone as
`22f5a1d` (ancestor of HEAD `6f0e39b`, blob `f5b51ba0` byte-identical at HEAD,
subject carries the row, parent `0cb2b2e` git35, child `474470d` git50, 1 file
+481); #2/25 in the drain and #2/10 in wave 1 on both clocks; flip lag 174 s
(2nd-smallest of the 19 relayed; wave-1 band 169-190 s, mean 182.70 s); age
7938 s with 97.8% pre-squash; READY->LANDED refused at [0 s, 7938 s] because
the row branch is gone from local refs, remote refs and unreachable objects
(the same-drain peer cut measured a 1007 s band while its branch survived);
first-try on searched negative evidence (no FIX relayed; exactly 1 commit names
the row). CHECK outputs above and on the RESULT line.

## FILES

studies/git25-wave216-landing-1212.md (new — this row's only changed file)