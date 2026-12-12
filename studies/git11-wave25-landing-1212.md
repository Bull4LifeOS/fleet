# Wave-25 relanding at 02:13:04Z: git11 subject row t_26121201281266665c — identity replayed, note chain not in clone

Slug: `git11-wave25-landing-1212` · Date: 2026-12-12 · Seat: git11 · Row: t_2612120224160f85e2 · Subject row: t_26121201281266665c

FILES: studies/git11-wave25-landing-1212.md (new, this study only)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Audit the subject row's own landing in the 02:13Z wave.
  The brief states the burst_lander flipped 25 git rows to done in
  about a minute (2026-12-12T02:12:49Z-02:13:47Z), the subject row
  t_26121201281266665c (seat git11) at 2026-12-12T02:13:04Z, zeroing
  the seat (leader probe 2026-12-12T02:24:04Z: OPEN=0). For the subject:
  rebuild the note chain (claim/SEEN -> READY at/by/sha -> LANDED
  note sha/at), give READY->LANDED latency or say why it cannot be
  measured from this clone, settle first-try vs FIX-rounds, and verify
  the landed sha's squash equivalence itself. Deliverable: this one
  file — evidence table with row ids + timestamps, >=5 dated sources,
  ranked conclusion (first = do first). Context cited, not touched:
  30 READY rows still awaited verdicts at the brief freeze, and the
  HELP-blocked rows stayed blocked (brief, tier B).
- **BEST:** Extend, do not rebuild. Reuse the subject study's own form
  (`studies/wave-landing-0126-audit-1212.md`: PASS-ID/PARTIAL-NOTE
  tiers, freeze block, git->hub lag ranges never back-filled), the
  same-wave audit form (`studies/git37-wave25-landing-1212.md`: chain
  graded per leg M/B/NIC, enumerated-position discipline), and the
  in-tree lander mirror `superleader/land_gate.py` (`decide()`: newest
  READY, SEEN window, no later FIX, sha prefix-matches head). Add only
  what this wave needs: the subject commit's squash-equivalence replay
  (landed bytes vs HEAD bytes, file-history count), and the same-wave
  ROUND-2 counterexample (git14/git41 in the brief) against reading
  first-try off a single landed commit. No new tool, no code changed.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
  2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). Subject commit
  `b7d848f963f53dc8551ce1ce4d6fe41f08c274b0` resolves, is an ancestor
  of HEAD, names seat git11 + the subject row id in its subject, adds
  exactly 1 file (245 insertions, 0 deletions), and its file bytes
  equal HEAD's bytes (15881 bytes); `git log --all` for that file
  shows exactly 1 commit (measured 2026-12-12). The 25 git commits of
  this landing form one block 2026-12-12T02:09:18Z-02:10:27Z (69 s,
  measured). Hub done_at seconds, READY/SEEN/FIX notes and the leader
  probe are brief/allocation-stated (tier B): no board note ledger
  lives in this clone (`.superleader/` is gitignored), so per-note
  seconds are tier-B negatives and are never invented below.
- **PLAN:** (1) stand-down check — allocated file absent here and in
  `git log --all` (done 2026-12-12; brief CHECK red first: grep
  exit 2); (2) replay the subject commit (resolve, ancestor, subject,
  files, committer UTC converted from -05:00, landed-bytes vs
  HEAD-bytes, file-history count); (3) grade each chain leg M/B/NIC
  against `land_gate.decide()`; (4) tabulate the 24 enumerated hub
  seconds from the brief and compute gaps/position 2026-12-12;
  (5) test the first-try reading against the same-wave ROUND-2 rows;
  (6) ranked conclusion, first = do first.
- **DONE-10/10:** target absent before this write (stand-down checked
  2026-12-12); file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave25-landing-1212.md`
  carries >=5 dated lines; subject chain tabulated with a tier per
  timestamp and the landed sha verified in git; >=5 in-threshold
  dated sources under `## Sources`; ranked conclusion with
  first = do first; `git status` shows only this studies file added
  by this row (the pre-existing harness `opencode.json` edit predates
  this row, is untouched, and is excluded from the commit); full
  suite green with the count on the READY note.

## Question

(a) Does the cited landed commit resolve to the subject row, and is
its content squash-equivalent at HEAD? (b) What is the subject's
READY->LANDED chain — READY second/sha, any prior FIX, LANDED
second — at a stated freeze? (c) Was the subject first-try, and what
must a leader do first next wave so that question is answerable at
all rather than merely arguable?

Freeze times, stated once and used everywhere below: git commit block
2026-12-12T02:09:18Z-02:10:27Z (69 s, 25 commits, measured M); hub
flip window 2026-12-12T02:12:49Z-02:13:47Z (58 s, 25 flips,
brief tier B); subject hub second 2026-12-12T02:13:04Z (brief
tier B); leader probe 2026-12-12T02:24:04Z (OPEN=0 for the zeroed
seats, brief tier B) — the hub-field freeze; this replay at HEAD
`a6c08562fa2b758de345c1724e3ec9a5197e8ae5` on 2026-12-12 for all
git fields.

Definitions: **M** = measured in this clone 2026-12-12 (git
log/show). **B** = brief/allocation-stated hub fields. **NIC** = not
in clone. **PASS-ID, PARTIAL-NOTE** = identity replayed in git (M)
while READY/FIX/SEEN remain tier-B/NIC negatives — a tier-B "none
found" is never upgraded to PASS. First-try (git48 form): a READY
that lands with no prior FIX; per K05 a FIX after a READY needs a
new READY answering it before the row is landable.

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B =
brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not
in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Subject identity: `studies/wave-landing-0126-audit-1212.md:3` names Seat git11 + Row t_26121201281266665c; its `:32-33` names branch `burst/t_26121201281266665c` at writing time | file content, landed commit below | M | Which row/seat this audit is about; the builder branch name at writing time | A claim/SEEN note or its second — git carries no hub notes |
| 2 | Landed commit exists: `b7d848f963f5`, subject names git11 + t_26121201281266665c, exactly 1 file (`studies/wave-landing-0126-audit-1212.md`, 245 insertions, 0 deletions, 0 email-like / home-path added lines) | committer 2026-12-12T02:09:33Z (from 2026-12-11T21:09:33-05:00) | M | The subject work landed as exactly its allocated file; identity **PASS-ID** | That any hub note said READY/SEEN, or its second |
| 3 | Squash equivalence: file bytes at `b7d848f` equal file bytes at HEAD `a6c08562fa2b` (15881 bytes each, byte-identical); `git log --all -- <file>` = exactly 1 commit; commit is an ancestor of HEAD | replayed 2026-12-12 | M | No post-landing edit to the subject file reached HEAD; the landed content survived unaltered | The pre-squash branch sha (never in this clone), or any hub note text |
| 4 | READY note (`READY <branch> <sha>`) naming this commit | second/by/sha-text not in clone | NIC (form: M, `superleader/land_gate.py:45-47`; sha-prefix leg `:139-143`) | Nothing alone — a required input shape, not evidence it occurred | Its occurrence, second, or author; the landed commit (row 2) only corroborates that a matching sha existed |
| 5 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `superleader/land_gate.py:145-157`) | Nothing alone in clone | That a checker/leader saw the work before landing |
| 6 | No FIX after the newest READY (K05); no FIX round before it | no FIX note in clone; git-side the file has exactly 1 commit ever (row 3) | NIC (rule: M, `superleader/land_gate.py:134-137`) | Only the git-side half: no second landed commit for this file exists | A hub-side FIX round — see Finding 2: same-wave ROUND-2 rows also land as one commit |
| 7 | Hub LANDED flip for the subject row (the 02:13 wave) | 2026-12-12T02:13:04Z | B | Position in the wave (table below); git->hub lag vs row 2 is 211 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |

Read strictly: rows 2-3 are PASS-ID for the subject. Rows 4-6 are
the lander's gate legs (`land_gate.decide`,
`superleader/land_gate.py:110-159`), reconstructable as a required
proof set but NIC as occurrences in this clone. Row 7 is the only
landing-second evidence and it is tier B. **READY->LANDED latency is
therefore not measurable from this clone**: the 211 s in row 7 is
git-commit -> hub-flip, a different interval — it bounds neither the
READY wait nor the lander queue. Any sentence of the form "READY at
HH:MM:SS, landed 211 s later" for this row would invent a timestamp;
this study does not write one.

## Wave position — the 24 LANDED seconds the brief enumerates

All seconds tier B (brief, 2026-12-12); order and gaps computed
2026-12-12. The full wave is brief-stated as 25 flips in 58 s
(2026-12-12T02:12:49Z-02:13:47Z); the brief enumerates seconds for
the 24 study seats below. The 25th git commit of the block (measured
M) is the git2 plan row `fcef317` at 2026-12-12T02:09:23Z, whose hub
second the brief does not enumerate — so position is stated as
**7 of 24 enumerated**, never 7 of 25. In git order the subject is
8th of 25 (after git42, git14, git2-plan, git47, git37, git35, git41).

| Pos (of 24) | Seat | LANDED (B) | Gap from prev (s) |
|---|---|---|---|
| 1 | git42 | 2026-12-12T02:12:49Z | — |
| 2 | git14 | 2026-12-12T02:12:51Z | 2 |
| 3 | git47 | 2026-12-12T02:12:55Z | 4 |
| 4 | git37 | 2026-12-12T02:12:58Z | 3 |
| 5 | git35 | 2026-12-12T02:13:00Z | 2 |
| 6 | git41 | 2026-12-12T02:13:02Z | 2 |
| 7 | **git11 (subject)** | **2026-12-12T02:13:04Z** | **2** |
| 8 | git48 | 2026-12-12T02:13:07Z | 3 |
| 9 | git16 | 2026-12-12T02:13:10Z | 3 |
| 10 | git33 | 2026-12-12T02:13:12Z | 2 |
| 11 | git44 | 2026-12-12T02:13:14Z | 2 |
| 12 | git18 | 2026-12-12T02:13:17Z | 3 |
| 13 | git45 | 2026-12-12T02:13:20Z | 3 |
| 14 | git17 | 2026-12-12T02:13:22Z | 2 |
| 15 | git43 | 2026-12-12T02:13:24Z | 2 |
| 16 | git36 | 2026-12-12T02:13:26Z | 2 |
| 17 | git46 | 2026-12-12T02:13:29Z | 3 |
| 18 | git49 | 2026-12-12T02:13:31Z | 2 |
| 19 | git20 | 2026-12-12T02:13:33Z | 2 |
| 20 | git50 | 2026-12-12T02:13:35Z | 2 |
| 21 | git7 | 2026-12-12T02:13:38Z | 3 |
| 22 | git34 | 2026-12-12T02:13:40Z | 2 |
| 23 | git38 | 2026-12-12T02:13:42Z | 2 |
| 24 | git32 | 2026-12-12T02:13:47Z | 5 |

Span of the enumerated 24: 58 s; gaps 2 s except four gaps of 3 s,
one of 4 s and one of 5 s (median 2 s, min 2, max 5; computed
2026-12-12). The brief's boundary claims check out as stated for
this subset: git42 first flip, git32 last flip of the wave (tier B)
— internal consistency only, not a re-measurement. The git block
(25 commits, 2026-12-12T02:09:18Z-02:10:27Z, median gap 2 s, measured
M) precedes the hub window by roughly 211 s at the subject
(02:09:33Z -> 02:13:04Z): two compressed sweeps, git first, hub
second — the same two-clocks pattern the subject study itself
flagged for the 01:26Z wave (its Finding 5).

## Findings

1. **Identity and squash equivalence are complete for the subject.**
   `b7d848f963f5` (2026-12-12T02:09:33Z, M) resolves, is an ancestor
   of HEAD, names seat git11 + the subject row, adds only the subject
   study (245 insertions, 0 deletions, 0 leak-hit added lines), and
   its file bytes are byte-identical at HEAD (15881 bytes, M). No
   wrong-sha or post-landing-edit land hides in this row.
2. **A single landed commit does not prove first-try — this wave
   carries the counterexample.** The brief explicitly marks git14
   (`t_2612120048395b90af`, hub 2026-12-12T02:12:51Z) and git41
   (`t_26121200484947d669`, hub 2026-12-12T02:13:02Z) as ROUND-2 FIX
   recoveries (FIX notes 2026-12-12T01:39:21Z / 01:39:44Z, rebase,
   new READYs 02:00:02Z / 02:01:27Z, tier B) — yet in git each lands
   as exactly one commit in the same block (`22575e3`, `e6120e8`,
   measured M). Squash/rebase erases FIX rounds from git history.
   The subject's git-side single commit (Finding 1) therefore cannot
   upgrade its hub-side first-try status: provably first-try 0/1,
   provably FIXed 0/1, bound [0/1, 1/1] — PARTIAL-NOTE, as the
   subject study's own tier rule requires.
3. **READY->LANDED latency is unmeasurable in clone; 211 s is a
   different interval.** Git commit 2026-12-12T02:09:33Z (M) to hub
   flip 2026-12-12T02:13:04Z (B) is 211 s of commit->flip lag across
   two clocks, paired by row id in the subject line. No READY second
   exists in clone (row 4), so no READY wait, lander-queue wait, or
   per-row verdict latency can be derived from it.
4. **The hub gate legs remain NIC and unupgradeable.** READY text/
   second, SEEN second, and per-row FIX check are absent in clone
   (rows 4-6) — the same verdict the same-wave git37 audit reached
   for its subject on 2026-12-12. The landed commit surviving is
   proof a landing happened, not proof of which legs the lander saw.
5. **Cadence is uniform in both clocks, so position is usable only
   as enumerated.** Hub median gap 2 s over 24 enumerated flips
   (2026-12-12, B); git median gap 2 s over 25 commits (M). The
   subject sits 7th of 24 enumerated (15 s after the enumerated
   start) and 8th of 25 in git order — the one-step difference is
   exactly the unenumerated git2-plan second, which is why the
   true hub position is quoted as a range-partial, not a rank.

## Ranked conclusion (first = do first)

1. **Export the hub note chain at flip time, row-id keyed** —
   claim/SEEN seconds, READY (at/by/branch/sha), FIX presence and
   order, LANDED sha/at — attached to the audit brief before the
   burst branch dies. This wave proves the cost again: for the
   subject row on 2026-12-12 the READY->LANDED latency and the
   first-try verdict are NIC forever from clone evidence, however
   clean the git identity is.
2. **Never read first-try off the landed commit count.** Same-wave
   git14/git41 are brief-stated ROUND-2 FIX recoveries landing as
   single git commits (2026-12-12) — squash erases rounds. Quote
   first-try only from the note export (rule 1), as a bound until
   then.
3. **Grade every landing in three separate totals** — git identity
   + squash equivalence (M, here PASS-ID 1/1), gate legs (B/NIC),
   strict evidence==LANDED (NIC in clone). Never merge them into one
   "verified", and label git->hub lag (subject: 211 s) as lag, never
   as READY->LANDED latency.
4. **Enumerate all 25 hub seconds before ranking positions.** The
   brief enumerates 24 of 25 (2026-12-12, B); the git2-plan second
   is the missing one (git position 3, `fcef317`, measured M). Until
   it is stated, write "7 of 24 enumerated / 8 of 25 in git order".
5. **Keep the byte-equivalence replay as the identity gate.**
   Landed-bytes == HEAD-bytes plus a 1-commit file history
   (2026-12-12, M) is what turned "flipped at 02:13:04Z" into
   "this exact content landed and was never edited after" — cheap,
   in-clone, and decisive for identity even where notes are NIC.

## Honest negatives

- No claim/SEEN second, READY second/by/sha-text, FIX note, or
  LANDED note text for the subject row exists in this clone; every
  such field above is NIC, and READY->LANDED latency is unmeasured,
  not zero.
- First-try for the subject is a bound [0/1, 1/1], not a verdict:
  Finding 2's same-wave counterexample forbids the git-side upgrade.
- The pre-squash branch sha named in any READY note is not in this
  clone; squash equivalence here means landed-commit bytes == HEAD
  bytes with a 1-commit file history (measured 2026-12-12), not a
  comparison against the builder's original branch head.
- True hub position of the subject within all 25 flips is not
  assigned: 7 of 24 enumerated (B seconds) and 8 of 25 in git order
  (M) are the two honest statements; the git2-plan hub second is
  unstated in the brief.
- Census percentages from the git48 study (2026-12-10) are cited
  only for the first-try definition; no prior-wave rate is applied
  to this subject.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_2612120224160f85e2 (hub window 2026-12-12T02:12:49Z-02:13:47Z, subject done 2026-12-12T02:13:04Z, 24 enumerated seconds, probe 2026-12-12T02:24:04Z) | 2026-12-12 | tool (brief-stated hub tier B) |
| S2 | `studies/wave-landing-0126-audit-1212.md` (subject study: seat/row header, builder branch, PASS-ID/PARTIAL-NOTE tiers, two-clocks finding) | 2026-12-12 | tool (subject file) |
| S3 | Git replay this round at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (subject commit `b7d848f963f5` resolve/ancestor/subject/files, landed-bytes vs HEAD-bytes, 1-commit file history, 25-commit block, gap arithmetic) | 2026-12-12 | tool (measured) |
| S4 | `superleader/land_gate.py` (`decide()` proof set: READY form lines 45-47, FIX-after-READY hold lines 134-137, sha-prefix leg lines 139-143, SEEN legs lines 145-157) | 2026-12-09 | tool (within 60d) |
| S5 | `studies/git37-wave25-landing-1212.md` (same-wave audit form: per-leg M/B/NIC grading, enumerated-position discipline) | 2026-12-12 | method (within 2y) |
| S6 | `studies/git48-lander-first-try-rate-1210.md` (first-try definition: a READY landing with no prior FIX) | 2026-12-10 | method (within 2y) |
| S7 | `tools/study_freshness_check.py` (dated-source rule used in the CHECK line) | 2026-12-10 | tool (within 60d) |

7 dated sources; tool sources S1-S4 and S7 are within 60 days of
2026-12-12, method sources S5-S6 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone. Proven-math basis,
flagged bare-year and not counted: Little's law for sequential
lander waits (1961) and Kendall tau for order claims (1938), via
the wave-audit form in S2/S5.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave25-landing-1212.md`
(>=5 required); `python3 tools/study_freshness_check.py studies/git11-wave25-landing-1212.md`
(exit 0, no STALE line); `git status` shows only this file added by
this row (harness `opencode.json` edit pre-existing, not committed);
full suite `python3 -m pytest -q` run via checker.

Files: studies/git11-wave25-landing-1212.md
