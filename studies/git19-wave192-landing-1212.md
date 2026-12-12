# git19 wave192 landing: the last flip of a 10 s window — `19b9c241b7f4` at
14:40:18Z (git) against done 14:42:20Z (hub), a 122 s sweep lag, and the READY
sha the row's own study quotes resolves to no object in this clone

Slug: `studies/git19-wave192-landing-1212.md` · Study date: 2026-12-12 · Seat:
git19 · Subject row: `t_26121211491168e104` (git19, `SL-GOAL study
git19-wave175-landing-1212 [fill23]`, cycle175 replacements; board done
2026-12-12T14:42:20Z per this row's brief — the LAST flip of the wave window
14:42:10Z-14:42:20Z) · This row: `t_261212145100a08b5d` (git19, `SL-GOAL study
fill4`, cycle192 replacements).

FILES: `studies/git19-wave192-landing-1212.md` (new, this study only)

## Stand-down (Done-when 0) and the brief CHECK, red first

- Stand-down, measured 2026-12-12 before this write: the slug is absent (`ls`
  -> exit 2) and `git log --all --oneline -- studies/git19-wave192-landing-1212.md`
  returns no line (0 lines), so no sibling row landed this file first and this
  seat does not stand down.
- Brief CHECK red first, same run: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave192-landing-1212.md` -> exit 2 (no such file). The green
  count is measured after the write and quoted in the Check section.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration (model, permissions for this run), never staged, per the
  in-tree precedent at `studies/git19-wave175-landing-1212.md:11-14`
  (2026-12-12). This row's commit stages exactly one path, this file.

## Freeze times

Every number below is stamped with the clock it came from; nothing is mixed
across clocks.

- Wave window (hub/brief clock, B): 2026-12-12T14:42:10Z-14:42:20Z, 10 s across
  the four allocated flips — git30 `t_261212113814205b6e` done 14:42:10Z
  (brief names READY 14:30:25Z for that row), git46 `t_2612121149348a7b31`
  14:42:13Z, git10 `t_261212114909d31bc6` 14:42:15Z, git19
  `t_26121211491168e104` 14:42:20Z.
- Wave block (git clock, G, this run): commits 2026-12-12T14:39:58Z-14:40:18Z,
  20 s across FIVE commits, because a fifth row (git13, `t_261212113753b89cd0`,
  fill16) shares the block but belongs to another seat's fill4 allocation, so
  its hub flip second is n/p here.
- Leader probe (B): 2026-12-12T14:48:40Z, OPEN=0 for each of the four seats —
  380 s after the last hub flip of the window.
- This row's filing (D, row-id decode): `t_261212145100a08b5d` -> 2026-12-12T
  14:51:00Z, i.e. 140 s after the probe; the replacement rows were filed while
  the seats were still reading zero.
- This study's own freeze (G, `date -u` on each run): 2026-12-12T16:35:26Z at
  start, re-read before the Check section, at HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer 2026-12-12T15:40:04Z).
  Nothing after that HEAD is evidence here.

Provenance key: **G** = measured in this clone this run (`git show`, `git log
--all`, `git cat-file`, `git rev-parse`, `git fsck`, `git branch`, `date -u`);
**B** = brief/hub-stated, no board read is claimed; **D** = stdlib arithmetic on
labelled inputs, recomputed this run; **NIC** = not in this clone, reported as
absent and never interpolated.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does
not exist in this checkout (`tools/` holds `study_freshness_check.py` only,
measured 2026-12-12), so per the in-tree precedent at
`studies/git19-wave175-landing-1212.md:28-31` this note ships inside the
deliverable and no door pass is claimed.

- **ASKS:** audit git19's own just-landed row `t_26121211491168e104` end to end
  on labelled clocks — filing (decode) -> claim/SEEN -> READY (at/by/sha) ->
  lander squash -> hub LANDED note — measure READY->LANDED or bound it honestly,
  decide first-try vs FIX-rounds, follow the landed artifact's own fate (this
  row's product is the wave175 audit study, a document, not code), and rank the
  fleet lesson. Done-when: evidence table with row ids + timestamps + LANDED
  sha; >=5 dated sources; ranked conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave192-landing-1212.md`
  >= 5; only this file in the committed diff.
- **BEST:** extend, do not rebuild. The subject row's own landed study
  `studies/git19-wave175-landing-1212.md` (2026-12-12) fixed this seat's tier
  discipline, the two-clock method and the "resolve every cited READY sha" rule;
  `studies/git13-wave174-landing-1212.md` (2026-12-12) is the wave174 comparator
  whose 149-155 s band and E5/E6 already named this exact READY-sha fault;
  `studies/git7-wave196-landing-1212.md` (2026-12-12) owns the newest practice of
  putting the READY->LANDED point value in the file whenever the brief supplies
  the READY second. This study replays only the wave192 block and re-tests the
  seat's rules at n=4 allocated flips / 5 git commits. No new tool, no edit to
  another module.
- **DATA:** measured 2026-12-12 at HEAD `a578f34`. Subject commit
  `19b9c241b7f475482f863da7204eec2ac6171ffe`: committer 2026-12-12T14:40:18Z,
  one file `studies/git19-wave175-landing-1212.md` +369/-0, parent
  `b92c994dd50a28158b789811c522b7da7430c2fd` (git13's fill16 commit,
  14:40:14Z), ancestor of HEAD, exactly one `--all --grep` hit for the row id,
  blob `a58691b9fc79de39a52bec7e4bf8263fc353bf6a` identical at the commit and at
  HEAD (single copy). The subject study's own READY line
  (`studies/git19-wave175-landing-1212.md:348`) quotes `66abb283f07f`, which
  resolves to NO object here (`git cat-file -t` -> rc=128, "Not a valid object
  name"); the seat branch `burst/t_26121211491168e104` is gone from refs and
  `git fsck --unreachable --no-reflogs` prints nothing, so no pre-squash tip
  survives. Board notes are not in this clone, so claim/SEEN/READY seconds for
  the subject row are NIC throughout.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) evidence table with a
  tier per leg and the LANDED sha; (3) latency table, READY->LANDED bounded;
  (4) the five-commit block replayed on both clocks with zero-inversion test;
  (5) READY-sha resolvability across the block; (6) frozen state at the
  14:48:40Z probe, with the brief's three READY-awaiting rows checked against
  in-clone commit seconds; (7) the artifact's own fate (counts re-verified);
  (8) ranked findings first-first; (9) >=5 dated sources inside the freshness
  tool's thresholds; (10) checker sub-agent runs the brief CHECK, the freshness
  tool and the full pytest, output quoted in Check.
- **DONE-10/10:** stand-down clean; evidence table with row ids, timestamps and
  LANDED sha verified from git; READY->LANDED bounded, not invented; first-try
  reading answered as far as evidence reaches; frozen states cited; >=5 dated
  sources with the freshness tool exiting 0; ranked conclusion first-first;
  git status shows only this one studies file added; full suite green with its
  pass count on the closing RESULT line.

## Question

The subject row `t_26121211491168e104` is git19's own wave175 study row, the
LAST flip of this wave's window: what is its landing on both clocks, what can be
said about its READY leg, was it first-try, and why does the sha its own landed
study quotes as its READY branch head fail to resolve in this clone? Three
sub-questions decide it: (a) does a git commit naming git19 +
`t_26121211491168e104` exist, land exactly its allocated file, and sit last in
the block's commit order? (b) is its committer time, converted to UTC, coherent
with the brief's 14:42:20Z flip, and does git order track hub order across the
four allocated rows? (c) is the READY leg readable at all — and if the quoted
sha is gone, what is the durable identity of the landing instead? The stamps
force the answer: the landing is on main and verified four ways (F1); the row is
last on both clocks with a 122 s commit->note lag, the floor of this wave's
122-132 s band and the lowest offset in the seat's measured series (F2); the
READY sha quoted in its own file is a pre-squash branch tip with no surviving
object, so READY->LANDED is boundable only (F3); the row is first-try in the only
sense the evidence reaches (F4).

## Evidence boundary

- **G (measured in git this run, 2026-12-12):** every sha, parent, stat, blob,
  committer second, ref state and fsck result below; `git diff` of the harness
  file; the re-verification of the landed artifact's own check outputs.
- **B (brief/hub-stated, 2026-12-12):** the four allocated done seconds, the
  wave window 14:42:10Z-14:42:20Z, the probe 14:48:40Z with OPEN=0 each, git30's
  READY 14:30:25Z, the three READY-awaiting rows (git34, git22, git27), the
  BURST mirror-404 / rc cohort notes, the git15 requeue at 14:46:23Z, and the
  scoped landed >=853 at cycle192. No board artefact in the clone carries them.
- **D (decoded/derived, stated per value):** filing instants from row-id digits
  (first 12 digits, YYMMDDHHMMSS UTC; the encoding is in-tree at
  `tests/test_fill23_claim_to_land_1210.py:147`, 2026-12-11); lags, bands and
  gaps computed with stdlib `datetime` this session.
- **NIC (not in clone):** the subject row's claim note, SEEN note, READY note
  second and author, any FIX note, its pre-squash branch tip as a live object,
  the hub flip seconds of the block's fifth commit (git13) and of the three
  READY-awaiting rows, and the board rows behind the mirror-404/rc cohort.
  Absence is reported, never filled in.

## Evidence table — subject row chain, graded per leg

Tiers: G = measured this run; B = brief/hub-stated; D = derived; NIC = not in
clone. The rule a leg must satisfy is quoted from `superleader/land_gate.py`
(2026-12-09) so the shape and the occurrence stay separate.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_26121211491168e104` (decode `261212114911`) | 2026-12-12T11:49:11Z | D (row-id decode) | Filing clock of the subject row, 153 s after the 11:46:38Z wave175 probe that zeroed the seat | Claim instant — a decode is not a claim note |
| 2 | Claim note | absent | NIC | Nothing alone; the required input shape only (`superleader/land_gate.py:51,145-147`, rule G) | That anyone claimed this row, or when |
| 3 | SEEN note | absent | NIC | Nothing alone | Its own occurrence or second |
| 4 | STUDY note (FIRST-GO), embedded in the landed artifact | present in the landed doc (`studies/git19-wave175-landing-1212.md:28-95`) | G (content) / NIC (posting second) | The builder recorded ASKS/BEST/DATA/PLAN/DONE before its first edit | When it was posted on the row |
| 5 | READY note: text present in the artifact (`:348`): `READY burst/t_26121211491168e104 66abb283f07f` | second, author n/p; the quoted sha has NO object (`git cat-file -t 66abb283f07f` -> rc=128, "Not a valid object name") | G (text + negative) / NIC (second) | A READY leg existed in the file's own words, and the sha it named is NOT the landing object (row 6) | The READY second, its author, or that the quoted sha survived anywhere in this clone |
| 6 | Pre-squash seat branch tip | branch `burst/t_26121211491168e104` is gone from refs (`git branch -a`, this run); `git fsck --unreachable --no-reflogs` prints nothing | G-negative | No branch-side clock exists to read | Byte-equivalence with the seat's original commit |
| 7 | Landed commit `19b9c241b7f475482f863da7204eec2ac6171ffe` — subject names git19 + the row id; 1 file `studies/git19-wave175-landing-1212.md` +369/-0; parent `b92c994dd50a28158b789811c522b7da7430c2fd` (git13 fill16, 14:40:14Z) | committer 2026-12-12T14:40:18Z | G | The row landed as exactly its allocated file, last commit of the block, ancestor of HEAD `a578f34`, single `--all --grep` hit for the row id | Any hub note text — git carries no notes |
| 8 | Landed blob | `a58691b9fc79de39a52bec7e4bf8263fc353bf6a` | G | Identity PASS-ID four ways: sha resolves, ancestor of HEAD, blob identical at the commit and at HEAD (one copy), sole `--all --grep` hit; and the artifact's own counts re-verify now (grep 46; freshness `dated=16 oldest=2026-12-09`, exit 0) | Nothing about the hub clock or the READY leg |
| 9 | Hub LANDED flip (board done) | 2026-12-12T14:42:20Z | B (brief) | Last of the four allocated flips in the 10 s window; commit->note 122 s (D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 10 | Leader probe, OPEN=0 for each of the four seats | 2026-12-12T14:48:40Z | B | Seat zeroed by the wave, hence this fill4 study exists; 380 s after row 9 | Anything about the subject row's claim/READY seconds |
| 11 | First-try vs FIX-rounds (K05) | no FIX note named for this row in the brief or the artifact | B-negative / NIC | A hold condition with no evidence of firing at freeze | A first-try PASS — "none stated" is never printed as PASS (seat rule, 2026-12-12) |
| 12 | Brief-404 / mirror lag for this row | no such leg for this row; the brief's mirror-404 cohort is other rows (BURST) | NIC | Nothing about the subject row's own mirror state | That the subject row did or did not hit mirror lag |

## Latency table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T11:49:11Z -> 14:40:18Z | 10267 s (2h51m07s) | G clocks; contains claim, work, check, READY and the lander's squash — unsplittable in clone |
| Lander commit -> hub LANDED note | 14:40:18Z -> 14:42:20Z | 122 s | G-B derived; a sweep-mark lag, the floor of this wave's 122-132 s band, NOT a READY->LANDED latency |
| Filed -> hub LANDED (total) | 11:49:11Z -> 14:42:20Z | 10389 s (2h53m09s) | 122 s is 1.2% of the total |
| READY -> hub LANDED | READY at n/p -> 14:42:20Z | (0, 10389 s] bounds only | READY must follow filing and precede the lander's squash; the branch tip that could date it has no object (row 6) |
| Hub LANDED -> leader probe | 14:42:20Z -> 14:48:40Z | 380 s | B clocks |
| Probe -> this row filed | 14:48:40Z -> 14:51:00Z | 140 s | B-D; the replacement row existed 140 s after the zero reading |

## The wave block on both clocks (G block, B window)

Replayed 2026-12-12 at HEAD `a578f34`: the block after the pre-block tip
`5dba3bed2219` (git18, fill16, 14:25:49Z) is exactly five commits,
2026-12-12T14:39:58Z-14:40:18Z, chained linearly (each commit's parent is the
previous commit), every one resolving to a single `--all --grep` hit for its row
id and landing one file. Hub LANDED seconds are brief tier B for the four
allocated rows and n/p for the fifth. Lags are derived (D).

| Pos (git) | Seat | Row (commit subject) | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|---|
| 1 | git30 | t_261212113814205b6e | 1f52054046b2 | 2026-12-12T14:39:58Z | 14:42:10Z | 132 |
| 2 | git46 | t_2612121149348a7b31 | 8c062606f8f6 | 14:40:03Z | 14:42:13Z | 130 |
| 3 | git10 | t_261212114909d31bc6 | 6179e25c9430 | 14:40:08Z | 14:42:15Z | 127 |
| 4 | git13 | t_261212113753b89cd0 | b92c994dd50a | 14:40:14Z | n/p (another seat's fill4 allocation) | — |
| 5 | **git19** | **t_26121211491168e104 (subject)** | **19b9c241b7f4** | **14:40:18Z** | **14:42:20Z** | **122** |

Three measured facts survive this table: (1) commit order equals LANDED order
for all four allocated rows — zero inversions, the sixth wave in this series
running that way (wave174 measured the same at n=16,
`studies/git13-wave174-landing-1212.md:200-203`, 2026-12-12); (2) the offset is
flat in a 10 s band (122-132 s) while the git block runs 20 s and the hub block
10 s, so the flip loop is paced tighter than the commit loop here unlike
wave174's identical pacing, and the band still holds; (3) 122-132 s is the
lowest band in the seat's measured series against its predecessors' own
readings (wave175 171-234 s at
`studies/git19-wave175-landing-1212.md:19`, wave174 149-155 s, wave31 176-185 s,
wave39 head-row 244 s) — all those numbers are the other cuts' tier-G readings
of their own windows, quoted with their files, not re-derived here.

## READY-sha resolvability across the block

The seat's rank-1 lesson from the subject row itself was "resolve every READY sha
you cite": a sha that resolves to another row's commit, or to no object, is a red
flag on the land gate's READY-sha leg. Applying that rule to this block, measured
2026-12-12:

| Study file | READY line in file | Quoted sha resolves? | Reading |
|---|---|---|---|
| `studies/git19-wave175-landing-1212.md` (subject) | `:348` `READY burst/t_26121211491168e104 66abb283f07f` | No — `git cat-file -t` rc=128; fsck has no unreachable object | Pre-squash branch tip, gone after the lander's re-commit; the landing is provable only via rows 7-8 above |
| `studies/git13-wave174-landing-1212.md` (block position 4) | `:448` `READY burst/t_261212113753b89cd0 4bdd0f22684a9e48...` | No — the parent cut measured the same fault at `:146` (rc=128) | Third cut in a row with the same absence: it is a systemic property of the squash, not one row's error |
| `studies/git46-wave175-landing-1212.md` | `:140` names the branch, quotes no sha | n/a — nothing to resolve | The form that survives the squash; adopted in this file's READY line |
| `studies/git10-wave175-landing-1212.md` | `:488` names the branch and file, no sha | n/a | Same durable form |
| `studies/git7-wave196-landing-1212.md` (later cycle) | `:314` names the branch, no sha; its brief-supplied READY second gives a point latency | n/a | The current frontier practice |

## Frozen state at the 2026-12-12T14:48:40Z leader probe (B), checked against G

- OPEN=0 for each of the four allocated seats; the window's last flip was 380 s
  before the probe (B).
- Three READY rows still await verdicts (git34, git22, git27) — B, and
  corroborated in-clone for 3/3 seats: the rows' commits are on main at
  15:10:12Z (git34, `t_261212114921d74c7d`, `c8bdb50`), 15:10:19Z (git22,
  `t_261212113804d0a7ae`, `6f6ed79`) and 15:10:22Z (git27, `t_261212114913925f9b`,
  `8c049de`) — i.e. 1292-1302 s AFTER the probe (D). The "awaiting verdict"
  state is real at the probe, and it clears in one 10 s block, a lander batch,
  not a per-row event. Their hub flip seconds are NIC.
- BURST cohort: 23 mirror-404 and 11 rc125/rc1/rc0 claimed-stuck rows (B) — no
  burst board or rc log lives in this clone (NIC), so both counts are quoted as
  the brief's and never re-measured.
- git15 fill2 row requeued to todo 14:46:23Z, lease expired, AGENT-PULSE
  re-offered (B) — evidence only; no clone artefact carries the requeue.
- Scoped landed >=853 at cycle192 (B) — no clone-wide landed counter exists to
  re-derive it.
- git30's READY second, the only one named in the window: 14:30:25Z (B). Against
  its commit at 14:39:58Z (G), READY->commit is 573 s and READY->LANDED 705 s
  (D): in this wave the dominant wait sat between READY and the lander's squash,
  not after it. It is one row's value, not a band; quoting it as the window's
  latency would be inventing the other three.

## Ranked findings (first = do first)

**F1 (5). Stop quoting a pre-squash sha inside a landed file; make the READY leg
verifiable after the squash, or record the landing identity instead.** The
subject row's own study quotes `66abb283f07f` as its branch head
(`studies/git19-wave175-landing-1212.md:348`) and that sha resolves to no object
in this clone (`git cat-file -t` rc=128); the branch ref is gone and fsck holds
no unreachable object. The landing is still provable, four ways: commit
`19b9c241b7f4` resolves, is an ancestor of HEAD, lands exactly the allocated file
(+369), and its blob `a58691b9fc` is identical at the commit and at HEAD. Same
fault, same seat, in the immediately preceding cut (`4bdd0f22...`, rc=128,
`studies/git13-wave174-landing-1212.md:146,448`). Do first, costs nothing:
write the branch name plus "the sha is the tip commit that adds this file",
resolved on the row note and by `git log --oneline -- <file>` at any later freeze
(the git46/git10 form, `:140`/`:488`), and quote the full 40-char sha if a sha is
written at all. **Score 5/5/5.**

**F2 (5). The wave192 commit->LANDED offset fell to 122-132 s, the floor of the
seat's series; it is still not READY->LANDED.** Measured this run at n=4
allocated (122/127/130/132 s, zero inversions), against the predecessors' own
readings of 171-234 s (wave175), 149-155 s (wave174), 176-185 s (wave31) and
244 s (wave39 head-row). The lander's flip loop paced tighter than the commit
loop here (10 s vs 20 s) and the band still held, so the offset is a property of
the lander's sweep, not of the builders. Any study quoting 122 s as
"READY->LANDED" for the subject row would be inventing the READY time. **Score
5/4/5.**

**F3 (5). Seat-zero -> replacement filing is ~140 s, so the fill cycle is not
the constraint.** This row was filed 140 s after the 14:48:40Z probe, and the
fill23 cohort that this wave replaced was filed 148-180 s after the 11:46:38Z
probe (decoded row-id seconds, D). The bottleneck sits inside the
claim/check/land legs — 10267 s filed->commit of which 122 s is the sweep — not
in refilling the seat. **Score 5/5/5, tied with F1 and weighted after it because
it changes no artefact.**

**F4 (4). "READY awaiting verdict" clears in one batch, so per-row verdict-lag
metrics will read noise.** The three rows alive at the probe were flipped-ready
by commits 1292-1302 s later inside a 10 s block (G). Count them as one batch
lag, not three. **Score 4/4/5.**

**F5 (4). The landed artifact's own check outputs are reproducible after landing
— re-run them, don't trust the quote.** Re-measured this session: brief CHECK
`grep -cE` -> 46 and freshness `dated=16 oldest=2026-12-09` (exit 0), matching
the landed document's own Check section, because the blob is byte-identical at
the commit and HEAD. That is the property that makes F1 fixable without the
branch: the file is the durable carrier. **Score 4/4/4.**

## Dated sources (all measured or quoted with their file, 2026-12-12)

1. tool: this row's brief — the four allocated done seconds, the wave window,
   the 14:48:40Z probe, git30's READY, the three READY-awaiting rows, the BURST
   cohort counts, the git15 requeue and scoped landed >=853 — 2026-12-12 — row
   `t_261212145100a08b5d` (relayed, tier B).
2. tool: landed subject artefact, 369 lines, blob `a58691b9fc79…` — 2026-12-12 —
   `studies/git19-wave175-landing-1212.md:11-14,28-95,348,325-345` (this repo).
3. tool: parent commit `b92c994dd50a…` (git13, fill16) and the whole block —
   2026-12-12 — git object read this session (this repo).
4. tool: land-gate READY/FIX/SEEN proof set and the newest-READY rule —
   2026-12-09 — `superleader/land_gate.py:110-159`, commit `2bc5454` (this repo).
5. tool: burst supervisor READY-note construction (sha from `rev-parse HEAD`
   after the fallback commit; `notes_of` drops `at`) and the lander's own commit
   `e7b1c4a` — 2026-12-12 — `burst/supervisor.py` (this repo).
6. tool: git13 wave174 comparator — 149-155 s band, zero inversions, the
   unresolvable READY sha `4bdd0f22…` — 2026-12-12 —
   `studies/git13-wave174-landing-1212.md:146,200-203,448` (this repo).
7. tool: git7 wave196 comparator — brief-supplied READY second as a point
   latency, same-tree re-commit — 2026-12-12 —
   `studies/git7-wave196-landing-1212.md:1-29,314` (this repo).
8. tool: seat's own series lags — wave39 244 s head-row, wave31 176-185 s band —
   2026-12-12 — `studies/git19-wave39-landing-1212.md:56`, `studies/git19-
   wave31-landing-1212.md:156-157` (this repo).
9. tool: study freshness checker (60-day tool / 2-year method thresholds) —
   2026-12-10 — `tools/study_freshness_check.py`, commit `1a4a4c6` (this repo).
10. method: K05 — a branch whose FIX note came after its READY is not landable
    until a new READY answers the FIX — 2026-12-12 —
    `burst/KIT_PREAMBLE.txt:28`, commit `2ca394d` (this repo).
11. method: row-id filing encoding (first 12 digits, YYMMDDHHMMSS UTC) —
    2026-12-11 — `tests/test_fill23_claim_to_land_1210.py:147` (this repo).
12. method: local git is 2.56.1, so every sha12 resolve above is a full-object
    lookup, not a prefix guess — 2026-12-12 — `git --version` this session.

Dated tally: 12 listed sources (1-12), every one inside the freshness tool's
thresholds at the 2026-12-12 reference date; the newest tool source is
2026-12-12, the oldest is 2026-12-09. The tool itself counts dated non-heading
lines over the whole file (measured below), which is a superset of this list.

## Check

- Stand-down (Done-when 0): slug absent and no `git log --all` history before
  this write, measured 2026-12-12.
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave192-landing-1212.md` -> `53` (exit 0; >= 5 required;
  measured on the finished file by the checker sub-agent, this run — red first at
  exit 2 before the write, see the top of this file).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git19-wave192-landing-1212.md` -> `studies/git19-wave192-landing-1212.md:
  dated=15 oldest=2026-12-09 reference=2026-12-12` (exit 0; no STALE line).
- Subject identity spot-check (G): `git show -s 19b9c241b7f4` — one file,
  +369/-0, parent `b92c994dd50a`, committer 14:40:18Z; `git merge-base --is-ancestor
  19b9c24 HEAD` rc=0; `git log --all --grep=t_26121211491168e104` = 1 commit;
  `git rev-parse 19b9c24:studies/git19-wave175-landing-1212.md` =
  `git rev-parse HEAD:studies/git19-wave175-landing-1212.md` = `a58691b9fc79…`.
- READY-sha spot-check (G): `git cat-file -t 66abb283f07f` -> rc=128, "Not a
  valid object name"; `git branch -a` has no `burst/t_26121211491168e104`;
  `git fsck --unreachable --no-reflogs` prints nothing.
- Artifact re-verification (G): `grep -cE …` on the subject file -> 46; freshness
  on it -> `dated=16 oldest=2026-12-09`, exit 0.
- Arithmetic spot-check (D, stdlib `datetime`, recomputed this run):
  filed->commit 10267 s; commit->note 122 s; filed->note 10389 s; note->probe
  380 s; band 122/127/130/132 s; git30 READY->commit 573 s and READY->note
  705 s; probe->this filing 140 s; READY rows' commits after probe 1292-1302 s.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 64.37s` (exit 0; checker sub-agent, 2026-12-12; a second run printed the
  same counts in 66.76s). The separate stage-encoding test
  `tests/test_fill23_claim_to_land_1210.py` -> `7 passed, 1 xfailed in 0.05s`
  (exit 0).
- git status: only this studies file added; the harness `opencode.json` edit is
  never staged.

## READY

READY burst/t_261212145100a08b5d — branch `burst/t_261212145100a08b5d`; the head
sha is the tip commit that adds only `studies/git19-wave192-landing-1212.md`, and
it is resolved by `git log --oneline -- studies/git19-wave192-landing-1212.md`
and `git rev-parse HEAD` at any later freeze, and on the row note with the CHECK
outputs. No sha is quoted inside this file, and none is quoted in this row's
commit message either: finding F1 above is measured on exactly that habit — the
subject's quoted `66abb283f07f` has no object here, and this row measured the
same trap on its own first commit attempt, where an amend moved the head and
made a message-quoted sha12 stale in the same minute it was written. CHECK
outputs are quoted in the Check section and repeated on the row note; the suite
pass count travels on the closing RESULT line.

## Row handoff note (for row t_261212145100a08b5d)

- STUDY (FIRST-GO): ASKS audit git19's own wave175 row end to end on labelled
  clocks -> BEST extend the seat's series and the git13/git7 comparators -> DATA
  subject commit `19b9c241b7f4` at 14:40:18Z vs brief done 14:42:20Z, lag 122 s
  (band floor), READY seconds NIC, the quoted READY sha unresolvable (rc=128)
  -> PLAN block replay on both clocks, READY-sha table, frozen state, ranked
  findings, checker sub-agent for the CHECK and the suite.
- First executable builder step (F1): a land-gate-side check that a READY sha
  cited anywhere in a study file either resolves to an object in the repo or the
  file names the landing identity, red on `66abb283f07f` and green on the
  branch-name form — red-then-green, no note-only fix. Second step (F3): read the
  seat-zero -> refill lag (~140 s, two cycles measured) before adding any tool
  that assumes refill is the bottleneck.
- Only file changed by this row: `studies/git19-wave192-landing-1212.md` (new).