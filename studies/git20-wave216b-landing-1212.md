# Wave-216b landing 19:28:43Z–19:29:07Z: git20's fill5 wave204b study row `t_26121217034934ff8b` — squash `01e6b5f` at 19:25:28Z flipped done 206 s later as the 3rd of six, but the real wait was the 1071 s finished→squash window, not the lander leg

Slug: `studies/git20-wave216b-landing-1212.md` · Study date: 2026-12-12 · Seat: git20
This row: `t_261212193306434bd9` (SL-GOAL fill6 / cycle-216b replacement, filed
2026-12-12T19:33:06Z by row-id decode). Subject row: `t_26121217034934ff8b`
(git20, SL-GOAL study `git20-wave204b-landing-1212` [fill5] / cycle-204b
replacement; hub LANDED 2026-12-12T19:28:54Z per this row's brief; landed squash
`01e6b5fb271627d5e1af198dc73d3793c0ac4356`, git committer 2026-12-12T19:25:28Z).

FILES: `studies/git20-wave216b-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed:
the wave-216b hub window is the six done seconds 2026-12-12T19:28:43Z–19:29:07Z
(first flip git16, last flip git19; tier B, this row's brief); the leader recount
reports OPEN=0 for each of the six seats (tier B, brief, minute precision, board
instant — used as context only, never in an interval). Git-measured clocks this
run (tier M, `git log`, converted from `-05:00`): the 20-commit study landing run
`8794594`(19:25:07Z)–`132342f`(19:55:03Z), and the subject squash `01e6b5f` at
2026-12-12T19:25:28Z. Repo freeze in this worktree: HEAD
`6f0e39b2f01fd88e70151e5482db515a58e287a1`, committer 2026-12-12T20:40:25Z,
equal to `origin/main` (0 ahead / 0 behind; tier M). Wall-clock freeze of this
study 2026-12-12T21:04:36Z UTC (`date -u`, measured this session). The board is
not in this clone (`.gitignore:8` excludes `.superleader/`), so no board clock is
recomputed here and no hub-side second is invented.

The label "wave-216b" is brief-supplied (cycle-216b replacements); the six commit
subjects carry the fill tags (`[fill5]`, `[fill17]`), not the word "wave" (tier M),
so it names this row's brief cycle, never a commit field.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit; `git diff --stat` = model/MCP/
subagent config, 1 insertion / 1 deletion). It is not this row's work, stays
unstaged, and is never committed by this row; the commit adds this study file by
explicit path, never `git add -A` (in-tree precedent `studies/git27-wave204-
landing-1212.md`, 2026-12-12).

## Stand-down (Done-when 0), measured before writing

- `test -e studies/git20-wave216b-landing-1212.md` -> absent.
- `ls studies/ | grep -c wave216b` -> 0.
- `git log --all -- studies/git20-wave216b-landing-1212.md` -> 0 commits.
- Sibling slugs in the same allocation (`git15`…`git19`) are also absent at this
  freeze; no row landed this slug first, so nothing is stood down and this file
  proceeds.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git20's wave-216b land — `t_26121217034934ff8b` (the fill5
  wave204b study row; hub done 19:28:54Z, mainline squash `01e6b5f`) — on labelled
  clocks: its note chain (claim/SEEN → READY at/by/sha → LANDED note sha/at),
  READY→LANDED latency as far as evidence bounds it, first-try vs FIX rounds, its
  position in the six-seat fill6 cohort and the 20-commit study landing run, then
  >=5 dated sources and a ranked fleet lesson (first = do first). Deliverable:
  this one studies file only.
- **BEST:** extend the same-seat and same-family precedents instead of rebuilding
  the method: `studies/git20-wave204b-landing-1212.md` is the subject payload
  itself (its own finished→hub finding: payload froze 16:28:49Z, reached hub
  30m11s later while the lander leg took 177 s), so its tier discipline
  (M/B/F/NIC/D), row-id pairing and bound-only READY→LANDED are reused here
  unchanged; `studies/git16-wave204b-landing-1212.md` measures the same offset leg
  on the adjacent wave-204b (offset FELL 200→173 s with position), giving the
  cross-wave contrast this audit's winner turns on. The gap only this file fills:
  wave-216b flips rise monotonically with commit position (6/6, 0 inversions) yet
  the commit→LANDED offset GROWS 199→212 s — the opposite direction to wave-204b —
  and the subject's dominant wait is the 1071 s finished→squash window (tier F→M),
  5.2× the lander's 206 s leg.
- **DATA:** measured 2026-12-12 in this clone at HEAD `6f0e39b2` and wall freeze
  21:04:36Z. Subject `01e6b5f`: parent `e3e8f9f` (git15), child `5abdd49`
  (git17), committer 2026-12-12T19:25:28Z, 1 file +455
  (`studies/git20-wave204b-landing-1212.md`, blob `95bd2ea`); subject names seat
  git20 + row id. Exactly one commit across `--all --grep=t_26121217034934ff8b`
  names the row; the landed file's path log is a single create and its blob is
  byte-identical at `01e6b5f` and HEAD. Subject file self-states freeze
  2026-12-12T19:07:37Z and repo HEAD `1e04f00` (committer 18:40:28Z, tier F).
  Board notes are not in the clone (`.gitignore:8`) and `notes_of` drops `at`
  (`burst/supervisor.py:102-106`), so claim/SEEN/READY seconds are NIC.
- **PLAN:** (1) stand-down check and the brief CHECK red first; (2) evidence
  table with a provenance tier per cell; (3) replay the subject squash, its
  parent/child, its file and blob-identity; (4) chain arithmetic on disjoint
  clocks, READY→LANDED only as a bound, finished→squash on tier F→M; (5) the
  six-seat fill6 table and the 20-commit run composition; (6) first-try verdict on
  named carriers; (7) ranked conclusion, winner first; (8) have the checker
  sub-agent run the brief CHECK, the freshness tool and the full suite, and record
  outputs below.
- **DONE-10/10:** evidence table carrying this subject row id, a tier per
  timestamp and its LANDED sha; commit→LANDED as a point (206 s) plus a
  READY→LANDED bound; first-try verdict as a carrier-bounded claim; the six-seat
  table and the 20-commit composition; the finished→squash window measured on
  F→M; >=5 dated sources inside thresholds (freshness exit 0); ranked conclusion
  with the winner first; `git status` shows this one studies file as the only path
  this row adds (the pre-existing `opencode.json` edit excluded); full
  `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git20's fill5 wave204b study row `t_26121217034934ff8b` flipped done at
2026-12-12T19:28:54Z (squash `01e6b5f`, committer 19:25:28Z), 3rd of the six
allocated wave-216b flips, zeroing the seat (OPEN=0 at the recount, tier B) and
creating this study's row. Which chain legs are repo-provable for that row, how
long was its READY→LANDED leg (and if only a bound, what are its endpoints and
why), was it first-try, where did it sit in the six-seat cohort and the 20-commit
study run, and how does its commit→LANDED offset compare with wave-204b's?

The stamps force: the commit names the row in its subject and is an ancestor of
HEAD, so pairing is git-provable (F1); no READY second and no board note survives
in the clone, so READY→LANDED is a bound, never a point (F2); the relayed done
second makes commit→LANDED a point, 206 s (F3); the row is first-try-in-evidence
— exactly one mainline commit names it and its file's path log is one create (F4);
wave-216b's offsets GROW with position (199→212 s) unlike wave-204b's fall
(200→173 s), so a wave's band direction must be read per-wave (F5); the subject's
fixed cost is the 1071 s finished→squash window on tier F→M, not the 206 s lander
leg (F6). The ranked lesson follows F5/F6.

## Prior work read first (cite, do not duplicate)

1. The subject payload — `studies/git20-wave204b-landing-1212.md:1-22`
   (2026-12-12): this row is its SL-GOAL fill5 audit row, filed 17:03:49Z by
   row-id decode; its own finished→hub finding (payload 16:28:49Z → hub +30m11s,
   lander leg 177 s) is the one-cycle-earlier same-seat instance of F6. Reused,
   not re-derived.
2. Same-wave, adjacent-cycle offset — `studies/git16-wave204b-landing-1212.md:210-245`
   (2026-12-12): wave-204b's five commit→LANDED offsets FELL 200→173 s with
   position; the same M/B/D tier discipline and the commit→LANDED point vs
   READY→LANDED bound split are reused and contrasted in F5.
3. Consumed-path / offset-drift method — `studies/git22-wave204b-landing-1212.md:107-160`
   (2026-12-12): hub-vs-clone labelling, the position-ordered offset band, and the
   bound-only READY→LANDED ("> 173 s" there, "0≤…≤179 s" in git16) both named, so
   this file states its bound convention explicitly rather than silently.
4. Note grammar and landing gate (code, re-read 2026-12-12) —
   `superleader/ready_note.py:48-65` (READY = `READY <branch> <sha12>`),
   `:84-130` (kinds READY/SEEN/FIX/LANDED); `superleader/land_gate.py:110-159`
   (`decide`: the newest READY decides; a FIX after it holds; the READY sha must
   prefix-match the branch head); `burst/supervisor.py:90-94,102-106` (`note`
   posts `by`+`note` only; `notes_of` maps to `{'by','note'}` and drops `at`);
   `.gitignore:8`.
5. Row-id decode convention — `tests/test_fill23_claim_to_land_1210.py:147`
   (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC.
6. Freshness rule — `tools/study_freshness_check.py:4-8` (2026-12-12): a dated
   source is a `YYYY-MM-DD` on a non-heading line under a `## Sources` heading;
   tool/model/API stale after 60 d, method after 2 y; a `Study date:` line sets
   the reference and is not itself a source.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-
stated 2026-12-12, not re-measurable in clone; **F** = self-stated freeze quoted
from the landed payload, not an independent clock; **D** = arithmetic on labelled
clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git20-wave216b-landing-1212.md`; row `t_261212193306434bd9` (decodes 19:33:06Z) | Absent at HEAD `6f0e39b2` before writing (measured): `git log --all -- <slug>` -> 0; `ls studies/ \| grep -c wave216b` -> 0; no sibling landed it first — no stand-down | M (E0) / D (row id) |
| E1 | Subject row `t_26121217034934ff8b`; row-id stamp | Filed 2026-12-12T17:03:49Z (first 12 digits `261212170349` = YYMMDDHHMMSS UTC; convention `tests/test_fill23_claim_to_land_1210.py:147`). This audit row decodes to 2026-12-12T19:33:06Z | D |
| E2 | Subject kind | SL-GOAL study `git20-wave204b-landing-1212` [fill5] (cycle-204b replacement), seat git20 — read from the squash subject | M |
| E3 | Claim / SEEN / READY notes for `t_26121217034934ff8b` (at/by/sha) | Required form exists in code (`ready_note.py:48-65`; `land_gate.py:110-159`; `supervisor.py:90-94`), but per-row seconds are not in this clone: `.superleader/` is gitignored (`.gitignore:8`) and `notes_of` drops `at` (`burst/supervisor.py:102-106`). Surviving: commit subject + brief's done second | NIC (seconds) / M (text) |
| E4 | Subject squash `01e6b5fb271627d5e1af198dc73d3793c0ac4356`, committer 2026-12-12T19:25:28Z; parent `e3e8f9f` (git15), child `5abdd49` (git17); 1 file +455 | Git-clock landing of the subject work: exactly one studies file (`git20-wave204b-landing-1212.md`, blob `95bd2ea`); subject names seat git20 + row id (`git show` this run); ancestor of HEAD (`git merge-base --is-ancestor` exit 0) | M |
| E5 | Landed file path log + blob identity | `git log --oneline -- studies/git20-wave204b-landing-1212.md` -> exactly 1 commit (the create in E4; no edit, no delete). Blob `95bd2ea` at `01e6b5f` == blob at HEAD (`git rev-parse` both) — a study row's deliverable is intact at HEAD, unlike a planner brief the Feed consumes | M |
| E6 | Hub LANDED (done) 2026-12-12T19:28:54Z for `t_26121217034934ff8b`; squash `01e6b5f` | Hub LANDED clock as allocated in this fill6 brief; stays B. The LANDED note text/sha is NIC; `01e6b5f` is the commit the row's work is provably in | B (time) / M (sha) |
| E7 | FIX rounds for the subject row | Exactly one commit across `git log --all --grep=t_26121217034934ff8b` names the row (E4); its file path log is a single create (E5). No FIX for the row in the brief or clone; hub FIX notes are NIC, so this is a tier-M/B negative, "first-try in evidence", not a per-row PASS | B (negative) / M |
| E8 | Subject file self-stated freeze 2026-12-12T19:07:37Z; frozen repo HEAD `1e04f00098d9a48c3425fa082a5c8f1c335973d5` committer 2026-12-12T18:40:28Z | Quoted from the landed payload's own header (E5 file). Tier F: a build-time claim, not an independent clock | F |
| E9 | wave-216b hub window done 2026-12-12T19:28:43Z–19:29:07Z; LEADER recount OPEN=0 each | Brief-supplied frame; recount instant is board-side, minute precision, tier B — treated as context, never used in an interval | B |
| E10 | The 20-commit study landing run `8794594`(19:25:07Z)–`132342f`(19:55:03Z) | All SL-GOAL study rows, first-parent contiguous; tags `[fill17]`×10, `[fill10]`×5, `[fill5]`×4, `[fill5b]`×1. Bracket before SL-C `029d793` (19:10:38Z), bracket after SL-X `ffdeb99` (19:55:05Z) | M |
| E11 | fill6 cohort (this row's six allocated seats) | Contiguous slice `d90e916`..`889e9b1` (rows 8–13 of E10); the ONLY four `[fill5]` rows in the run (git15/git16/git19/git20) plus two `[fill17]` rows (git17/git18) | M |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed→LANDED |
|---|---|---|
| Filed (E1 row-id stamp) → squash (E4, git) | 8499 s (2 h 21 m 39 s) | 97.63 % |
| Squash (E4, git) → hub LANDED note (E6) | 206 s | 2.37 % |
| Filed → LANDED note (total) | 8705 s (2 h 25 m 05 s) | 100 % |

READY→LANDED latency, honestly graded: the READY second is NIC (E3), so no point
value is computable. The cause is measured in code, not guessed: `notes_of` drops
`at` (`burst/supervisor.py:102-106`) and the board is gitignored (`.gitignore:8`;
E3). A lander lands only on a READY that names the branch head
(`ready_note.py:48-65`; `land_gate.py:139-147`), so the READY is posted at/after
the head commit it names and before the flip: **0 s ≤ READY→LANDED ≤ 206 s**, a
code-ordered bound capped by commit→LANDED, never a point. (The wave-204b
precedents state this same fact two ways — `0≤…≤179 s` in git16, `>173 s` in
git22; this file fixes its convention at the git16 form because the subject
commit carries the landing content directly, and names it so the choice is not
silent.) Any sentence quoting a point READY→LANDED here would invent a hub
second; this study does not write one.

**Finished→squash window (F→M, the study-row's real fixed cost):** the subject
file self-states its content freeze at 19:07:37Z (E8, tier F). That frozen content
reached main in `01e6b5f` at 19:25:28Z (E4, tier M): a
**finished→squash wait of 1071 s (17 m 51 s)**, and finished→hub-LANDED of
**1277 s (21 m 17 s)**. The lander's own leg (206 s) is 0.16× that window; the
frozen repo head the file saw (`1e04f00` @ 18:40:28Z, E8, tier F) to the squash is
wider still (44 m 49 s), because six sibling squashes land in between (E11). This
is the same-seat, one-cycle-earlier shape the subject payload itself recorded
(16:28:49Z → hub +30m11s vs a 177 s lander leg, Prior work 1): for a
study-of-a-landing row the dominant latency is the finished→picked-up window, not
the squash→LANDED leg.

## Wave position — the six fill6 seats, replayed from git this run

Hub done seconds tier B (this row's brief); git committer stamps tier M
(`git log` this run, converted from `-05:00`); filed stamps tier D (row-id decode);
kind/fill read from each subject (M); lags, gaps and filed→LANDED tier D.

| Pos | Seat | Row (git sha) | Fill | Filed (D) | Commit (M, UTC) | Hub LANDED (B, UTC) | commit→LANDED (s, D) | Flip gap from prev (s, D) |
|---|---|---|---|---|---|---|---|---|
| 1 | git16 | `d90e916` | fill5 | 17:03:46Z | 19:25:24Z | 19:28:43Z | 199 | — |
| 2 | git15 | `e3e8f9f` | fill5 | 17:03:44Z | 19:25:26Z | 19:28:48Z | 202 | 5 |
| 3 | **git20** | **`01e6b5f`** | **fill5** | **17:03:49Z** | **19:25:28Z** | **19:28:54Z** | **206** | **6** |
| 4 | git17 | `5abdd49` | fill17 | 17:22:05Z | 19:25:30Z | 19:28:58Z | 208 | 4 |
| 5 | git18 | `b36cf91` | fill17 | 17:22:07Z | 19:25:33Z | 19:29:02Z | 209 | 4 |
| 6 | git19 | `889e9b1` | fill5 | 17:03:47Z | 19:25:35Z | 19:29:07Z | 212 | 5 |

Computed 2026-12-12 (D on B hub seconds + M git stamps): the six commit→LANDED
lags run 199, 202, 206, 208, 209, 212 s — mean 206.0 s, median 207 s, range 199–
212 s. The six commits span 11 s (19:25:24Z–19:25:35Z); the six flips span 24 s
(19:28:43Z–19:29:07Z). Sorting the six rows by git committer stamp gives exactly
the hub LANDED order: 6 of 6 matched by row id in the commit subjects, 0
inversions. The subject is 3rd of 6 in both orders.

**The tail expands here, the opposite of wave-204b.** Commit spacing averages 2.2
s per seat but flip spacing averages 4.8 s per seat, so the offset grows +199→
+212 s with position. wave-204b's five offsets FELL 200→173 s with position (Prior
work 2): its flips compressed faster than its commits. Two waves, opposite drift
directions — so a wave's band shape is measured from that wave's own commits, never
carried from the previous one. This is arithmetic on two labelled clocks, not a
claim about lander scheduling.

**The six sit inside a 20-commit study landing run (E10/E11).** `8794594`
(19:25:07Z) … `132342f` (19:55:03Z), all SL-GOAL study rows, tags `[fill17]`×10,
`[fill10]`×5, `[fill5]`×4, `[fill5b]`×1, bracketed by SL-C `029d793` (19:10:38Z)
before and SL-X `ffdeb99` (19:55:05Z) after. The fill6 cohort is rows 8–13, the
only `[fill5]` block; the run is a multi-fill sweep (the fill6 seats are not all
one prior fill — four `[fill5]`, two `[fill17]`). The cohort's commits land in the
run's fast head (19:25:24–35Z) and flip soon after (19:28:43–54Z), while the
run's later studies squash up to 19:55:03Z; their hub flips are board-side and
none is invented here.

## Findings

1. **The subject landed first-try, and the latency is filing/queue-dominated.**
   filed→squash is 8499 s (97.63 %, D) against squash→LANDED 206 s (2.37 %, D):
   the fill5 turn plus queue before the lander's sweep, not the landing, is the
   latency. Filing time is a row-id decode, not claim time, so 8499 s is a
   work-plus-queue bound.
2. **READY→LANDED has no point value in this clone; the 206 s proxy carries its
   label.** The READY second is NIC for a structural reason (`notes_of` drops `at`;
   `.superleader/` is gitignored) and the code-ordered bound is
   0 s ≤ READY→LANDED ≤ 206 s. No point READY second is invented; the bound
   convention is named, not silent.
3. **The study row's real fixed cost is the finished→squash window, not the lander
   leg.** finished 19:07:37Z → squash 19:25:28Z = 1071 s (F→M), 5.2× the 206 s
   lander leg; finished→hub 1277 s. Same-seat one cycle earlier the payload logged
   the identical shape (finished→hub 30m11s vs a 177 s lander leg). A lander-
   latency target set on the 206 s leg alone understates end-to-end study-row
   latency ~5×.
4. **wave-216b offsets GROW with position; wave-204b offsets FELL.** 199→212 s
   here against 200→173 s there. The two waves share the same 0-inversion
   commit↔flip order but opposite drift, so "the wave's lag band" must be spelled
   out per-wave from that wave's commits. This is the audit finding a next-wave
   freeze note most needs.
5. **The land verifies in-clone, recovered not trusted, by file presence + blob
   identity.** The brief gave no sha; `01e6b5f` is the only commit naming the row,
   resolves, is an ancestor of HEAD, and its file's path log is exactly one create
   with blob `95bd2ea` equal at squash and HEAD (E5). A study row's deliverable
   stays at HEAD — unlike an SL-PLAN brief the Feed consumes — so the equivalence
   check here is blob-equality, not a consumed path log.
6. **One wave flushed a multi-fill cohort; "the fill5 wave" would name only four of
   the six.** The six seats are four `[fill5]` + two `[fill17]` rows (E11); the
   wave-mates are not one fill batch, exactly as the git22-wave204b study warned
   for plan rounds. A "wave N landed" claim must say which rows.
7. **The recount is context, not an interval input.** OPEN=0 per seat is a
   board-side snapshot (tier B, minute precision); it records that the six landed
   and the seat emptied, and is never used here to compute a duration.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1–5, 5 best): CLOCK — keeps git/hub/payload
clocks separate and named; EVID — decidable from row-id keyed stamps and files
already in the repo; COST — misreads/rows saved on the next wave freeze; REUSE —
uses existing gates/pins/tests, builds no new module; NEW — fills a gap no prior
study already fills (avoids duplicating the payload it audits).

| Rank | Option | CLOCK | EVID | COST | REUSE | NEW | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. **Per-wave offset direction + study-row finished→squash window:** on each wave freeze, read commit→LANDED from that wave's own commits and name its drift direction (wave-216b rose 199→212 s; wave-204b fell 200→173 s — never carry a prior band); and for study-of-landing rows report finished→squash (file self-freeze → landing squash, tier F→M, here 1071 s) beside squash→LANDED (206 s), since the queue wait, not the lander leg, is the fixed cost (winner) | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | B. Recover LANDED sha by row-grep; verify with ancestor-of-HEAD + single-create path log + blob-equality (not diff-to-HEAD); report READY→LANDED only as a code-ordered bound with its convention named | 5 | 5 | 3 | 5 | 4 | **22** |
| 3 | C. Judge first-try on named carriers only — single squash names the row, one-create path log, no FIX trace in clone/brief — "first-try in evidence" with the hub-note caveat attached | 5 | 4 | 3 | 5 | 3 | **20** |
| 4 | D. Scope hygiene: stand-down slug check first; commit by explicit path, never `git add -A`; leave the pre-existing `opencode.json` edit unstaged | 4 | 4 | 2 | 5 | 2 | **17** |
| 5 | E. REJECTED: quote one commit→LANDED offset as "the wave's lag"; report only the lander leg and omit the finished→squash window; or assume wave-216b matches wave-204b's falling band | 1 | 1 | 2 | 1 | 1 | **6** |

**Winner: A.** Findings 3 and 4 decide it. At 19:25:28Z the lander leg was a tidy
206 s, but the row sat finished since 19:07:37Z — a 1071 s finished→squash window
the brief never surfaces and a lander-SLO on the 206 s leg would miss entirely;
and the offset direction flipped between wave-204b (fell 200→173 s) and wave-216b
(rose 199→212 s), so the "~200 s and compressing" band a reader might carry from
the fill5 audits would misread this wave's tail. A costs one `git log` per wave
freeze plus one header read per study row, builds nothing new (K12), and breaks
both traps at once. B/C/D are the audit disciplines this file runs while A is not
yet a standing rule; E is refuted by Findings 2, 3 and 4.

### First executable step (follow-up builder row)

On the next wave-freeze note, for each flushed row print: row id | filed stamp
(row-id decode) | squash sha + committer clock | hub LANDED clock |
commit→LANDED point | the wave's offset list in position order with its named
drift direction (rose/fell) | finished→squash window from the payload's own
self-freeze when the row is a study | READY→LANDED bound (or NIC) | verdict tier
per cell. Checks: no point READY→LANDED number appears; every duration sums
filed→LANDED on disjoint legs; the drift direction is read from that wave's commits
and a sentence comparing two waves names both; the brief CHECK and the freshness
checker pass on the file; the full suite is green.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-8`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill6 brief — six done seconds, hub window 19:28:43–19:29:07Z, OPEN=0 recount, other-open-rows context | 2026-12-12 | row `t_261212193306434bd9` brief: git20 done 19:28:54Z | tool (60 d) | E6/E9; wave-table hub column; always labelled B |
| S2 | Subject squash replay in-clone (committer clock, parent, child, files, blob, subject row id, ancestor check) | 2026-12-12 | `01e6b5fb271627d5e1af198dc73d3793c0ac4356` (`git show`/`git rev-parse` this run) | tool (60 d) | E4; Findings 1, 5 |
| S3 | Landed file path log + blob identity (single create; `95bd2ea` at squash == HEAD) | 2026-12-12 | `git log -- studies/git20-wave204b-landing-1212.md`; `git rev-parse 01e6b5f:`/`HEAD:` this run | tool (60 d) | E5; Finding 5 |
| S4 | The 20-commit study landing run: brackets and fill composition | 2026-12-12 | `8794594`(19:25:07Z)–`132342f`(19:55:03Z); brackets `029d793`, `ffdeb99`; tags `[fill17]`×10/`[fill10]`×5/`[fill5]`×4/`[fill5b]`×1 | tool (60 d) | E10/E11; Finding 6 |
| S5 | Sibling fill6 commits with committer stamps | 2026-12-12 | `d90e916`, `e3e8f9f`, `5abdd49`, `b36cf91`, `889e9b1` (`git show` this run) | tool (60 d) | wave table; Finding 4 |
| S6 | Subject file self-stated freeze (finished→squash window) | 2026-12-12 | `studies/git20-wave204b-landing-1212.md:18-21` (freeze 19:07:37Z, repo HEAD `1e04f00` @ 18:40:28Z), tier F | tool (60 d) | E8; Findings 3 |
| S7 | Note/gate code re-read this run (why READY seconds are NIC + the bound) | 2026-12-12 | `superleader/ready_note.py:48-65,84-130`; `superleader/land_gate.py:110-159`; `burst/supervisor.py:90-94,102-106`; `.gitignore:8` | tool (60 d) | E3; Finding 2; bound convention |
| S8 | Subject payload's own finished→hub finding (one cycle earlier, same seat) | 2026-12-12 | `studies/git20-wave204b-landing-1212.md:1-22` (16:28:49Z → hub +30m11s vs 177 s lander leg) | method (2 y) | Finding 3; winner A |
| S9 | Cross-wave offset contrast (wave-204b offsets fell 200→173 s) | 2026-12-12 | `studies/git16-wave204b-landing-1212.md:210-245`; `studies/git22-wave204b-landing-1212.md:107-160` | method (2 y) | Finding 4; winner A |
| S10 | Row-id decode convention | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2 y) | E1/E11; chain origin |

Dated sources inside their class: S1–S10 = 10. Proven math (flagged, any age, not
counted): interval subtraction on one clock; leg share = leg / sum of disjoint
clock legs on one row; mean/median offset on one clock; order test = absence of
inversions between two total orders paired by row id.

## Risks and open questions

- **The hub done seconds stay B until a board note quote lands.** If a later board
  read contradicts E6 (19:28:54Z), the 206 s point, the wave position and the
  offset band move; the filed→squash leg (8499 s, D on M) and the structural READY
  bound do not.
- **READY/SEEN/FIX/recount seconds are NIC.** A board dump could upgrade E3/E7/E9;
  until then no point READY→LANDED, no per-row first-try PASS and no recount
  timing claim is made. "First-try" means first-try-in-evidence.
- **The finished→squash window rests on a tier-F self-freeze.** 19:07:37Z is the
  payload's own header claim, not an independent clock (E8); the gap to the squash
  (M) is arithmetic, but the payload could have been edited after its stated
  freeze without a second commit — the single-create path log (E5) bounds, not
  eliminates, that.
- **The offset-drift comparison is between two small, different cohorts.** wave-216b
  (six rows, 4 fills) vs wave-204b (five rows, git16 study) are not the same set;
  the direction contrast is reported as two waves' own arithmetic, not a lander law.
- **The run's later studies' hub flips are board-side and unmeasured**; the 20-commit
  run is bounded on the git clock only (E10), and no hub time is invented for the
  non-cohort rows.
- **`opencode.json` is pre-existing harness state**, modified before this row; it is
  never staged or committed here — the commit adds only this study file.

## FILES

studies/git20-wave216b-landing-1212.md (new, this file only)

## Check lines

Recorded on this branch, 2026-12-12, each number the command's own output
(checker sub-agent re-ran every one):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave216b-landing-1212.md` -> `41` (floor >= 5 met; 10 dated sources in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave216b-landing-1212.md --today 2026-12-12` -> `studies/git20-wave216b-landing-1212.md: dated=10 oldest=2026-12-11 reference=2026-12-12`, exit 0, no STALE.
- Stand-down: `git log --all -- studies/git20-wave216b-landing-1212.md` -> 0 commits before this write (E0).
- Scope: after commit, `git show --stat HEAD` -> 1 file changed (this study only); before commit `git status --short` was `?? studies/git20-wave216b-landing-1212.md` plus ` M opencode.json` (pre-existing, never staged).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`, exit 0.
- Independent numeric re-verification (second checker run), all MATCH: committer 19:25:28Z + subject row id; `--all --grep` -> exactly 1 commit; ancestor-of-HEAD exit 0; blob `95bd2ea` equal at squash and HEAD; offsets 199/202/206/208/209/212 s; chain legs 8499 / 206 / 8705 / 1071 s; run tags `[fill17]`×10 `[fill10]`×5 `[fill5]`×4 `[fill5b]`×1.

## READY line

READY burst/t_261212193306434bd9 — the content commit carries this study; the
branch tip at push adds this READY/check record on top of it. CHECK output is
recorded above per done-when 3. Subject-row LANDED sha, recovered by row-grep and
verified in-clone: `01e6b5fb271627d5e1af198dc73d3793c0ac4356` (row
`t_26121217034934ff8b`, hub done 2026-12-12T19:28:54Z, clone committer
19:25:28Z).