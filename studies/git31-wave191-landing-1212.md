# git31 wave191 landing: subject row t_261212114916b81898 done 14:28:04Z — a 155 s commit->note inside a 52 s burst, a 44 s note span that inverts wave175's 2.05x, and READY->LANDED still a bound

Slug: `git31-wave191-landing-1212` · Study date: 2026-12-12 · Seat: git31 ·
Subject row: `t_261212114916b81898` (SL-GOAL fill23 cycle175 replacements:
study git31-wave175-landing-1212; done 2026-12-12T14:28:04Z per this row's
fill12 brief) · This row: `t_261212143655ccb723` (SL-GOAL fill12 cycle191
replacements: study git31-wave191-landing-1212, seat git31).

## Freeze times (stated, never smoothed over)

- Brief-relayed wave window (this row's fill12 brief, tier B): 14 git rows
  landed 2026-12-12T14:27:44Z-14:28:28Z (44 s), zeroing the twelve seats
  allocated in this brief; leader probe 2026-12-12T14:35:58Z, OPEN=0 for each
  allocated seat; git31 allocation `t_261212114916b81898 done 14:28:04Z`;
  scoped landed >=848 (cycle191); 1 READY row (git30) still awaits verdict at
  brief time.
- Git freezes (tier G, measured in this worktree 2026-12-12): the 14-commit
  chunk spans 2026-12-12T14:24:57Z-14:25:49Z (52 s), first parent
  `11e01dc7f2f4af3898da46eb2318734d987d1285` (Feed, 2026-12-12T14:15:57Z);
  subject commit `ca9068394629e4bf59c3726367952c0fe46aceb8`
  (2026-12-12T14:25:29Z); repo freeze HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`
  = `origin/main`, committer 2026-12-12T15:40:04Z (2026-12-12T10:40:04-05:00);
  wall-clock freeze of this study 2026-12-12T16:50:34Z (`date -u`, measured this
  session). The hub board is not in this clone, so no board clock is recomputed
  here: every hub second is brief-relayed and labelled.
- This fill12 row's own filing (row-id decode, tier D): 2026-12-12T14:36:55Z.

## Stand-down (Done-when 0)

Measured 2026-12-12 at build start: `studies/git31-wave191-landing-1212.md`
does not exist (direct path check), `git log --all -- ` on that exact path
returns 0 commits, and a worktree-wide glob for `*wave191*` returns 0 files, so
no sibling row landed this slug first and nothing is stood down. Write proceeds.

## STUDY note (FIRST-GO, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does
not exist in this checkout (measured 2026-12-12: `tools/` holds
`study_freshness_check.py` only), so per in-tree precedent
(`studies/git31-wave175-landing-1212.md` STUDY note, `studies/git31-wave39-landing-1212.md:244-246`)
the note ships here and the operative checks are the freshness tool, the brief
CHECK and the full suite.

- ASKS: audit seat git31's just-landed row `t_261212114916b81898` from the
  14:27Z-14:28Z landing wave - its note chain (claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at) as far as this clone carries it, the READY->LANDED latency
  or an honest bound, first-try vs FIX-rounds, the chunk it landed inside,
  >=5 dated sources and a ranked fleet lesson (first = do first). One new file
  only, this slug. git31 has no separate blocked row named in this brief; that
  absence is stated, not assumed for other cohorts.
- BEST: extend, do not rebuild. The two-clock method, the squash three-way test
  (ancestor + blob + empty diff), the bounded-latency rule and the tiered
  evidence table are proven for this seat across the wave27/28/32/35/38/39/175
  cuts. The gap this file owns is the 14:2xZ cut: the landed commit IS in this
  clone and is blob-identical at HEAD (so the squash test runs for real), and
  the chunk shows three properties no prior cut measured for this seat - a note
  span SHORTER than the commit span (44 s vs 52 s, the inverse of wave175's
  60 s vs 123 s), a per-row lag band tightened to 153-167 s, and 11/11
  study-commit subject slugs that resolve to real paths (against 0/20 in the
  wave175 chunk).
- DATA: read 2026-12-12. (1) This row's brief: 14 rows done 14:27:44Z-14:28:28Z,
  probe 14:35:58Z OPEN=0 for the twelve allocated seats, git31 allocation
  `t_261212114916b81898 done 14:28:04Z` (plus git1's second row
  `t_2612121415526e8a49 done 14:28:25Z`), scoped landed >=848, 1 READY row
  (git30) awaiting verdict, 18 mirror-404 + 17 claimed-stuck BURST rows, 7
  HELP7-released todo unclaimed, git15 fill2 row claimed+expired.
  (2) Git, measured this session: subject commit `ca906839...`, committer
  2026-12-12T14:25:29Z, single parent `a02998f4...` (the git39 commit of the
  same chunk), one file added `studies/git31-wave175-landing-1212.md` +421/-0;
  chunk replay 14/14; blob `e38a6725...` identical at the commit and at HEAD;
  all 11 landed study files blob-identical at HEAD (0 missing); the READY sha
  named inside that study (`7facb6d7...`) is absent from every ref.
  (3) Row-id decode (`tests/test_fill23_claim_to_land_1210.py:147-149`): subject
  filed 2026-12-12T11:49:16Z, this row filed 2026-12-12T14:36:55Z.
  (4) Negative results, verified 2026-12-12: the hub claim/SEEN/READY seconds
  are not in this clone and not relayed by this brief; the local branch
  `burst/t_261212114916b81898` is gone; `git log --all --grep` the subject row
  id returns exactly one commit. All intervals below are stdlib `datetime`
  arithmetic computed 2026-12-12.
- PLAN: (1) stand-down check (done above); (2) tabulate the subject chain with a
  provenance tier per cell; (3) verify landing equivalence by ancestor + blob
  identity, not by trusting the note text; (4) replay the chunk from git and
  compute both spans (commit span, note span), the flush tail and the per-row
  lag sequence, including its upticks; (5) measure subject-slug path resolution
  chunk-wide before asserting anything about the slug key; (6) bound
  READY->LANDED, never invent it; (7) rank fleet lessons, winner first;
  (8) checker sub-agent runs the brief CHECK, the freshness tool and the full
  pytest, and its output goes in the Check section.
- DONE-10/10: evidence table (row id + timestamps + LANDED sha) with freeze times
  stated and a tier per cell; >=5 dated sources inside thresholds (freshness tool
  exits 0); ranked conclusion winner first; the slug-resolution measurement is
  chunk-wide (n=11); `git status` shows only this one studies file added
  (`opencode.json` is harness seat config, pre-existing, left uncommitted per
  landed precedent `studies/git31-wave175-landing-1212.md` CHECK section);
  full `python3 -m pytest -q` green with the pass count on the RESULT line.

## Question

Seat git31's subject row `t_261212114916b81898` was flipped done at
2026-12-12T14:28:04Z on the hub-note clock - the 8th of the 13 allocated flips
this brief relays, inside the 14-row window 14:27:44Z-14:28:28Z that zeroed the
twelve allocated seats (OPEN=0 at the 14:35:58Z probe). Its landed commit
`ca906839...` carries committer time 2026-12-12T14:25:29Z. Which clock was this
row actually on, how tight is the commit->note lag inside this chunk, is the
landed content the content at HEAD, how long was READY->LANDED when the READY
sha itself is not in this clone, and what single fleet lesson should a leader
act on first? Answer the stamps force: the landing is on main, an ancestor of
HEAD, squash-equivalent and blob-identical at HEAD (F1); the commit->note lag
is 155 s for this row inside an allocated band of 153-167 s (n=13, median
157 s, mean 158.15 s), and the band's shape is flat with three local upticks,
not monotone (F2); the note span (44 s) is SHORTER than the commit span (52 s),
inverting wave175's 2.05x, while the flush tail is stable at 115 s against
wave175's 111 s (F2); READY->LANDED is boundable only (155 s <= x <= 9528 s),
because the READY sha named in the landed study is absent from every ref here
(F3); first-try holds in evidence (F4); and the chunk-wide measurement that
decides the ranked lesson is that 11/11 study-commit subject slugs resolve to
real paths here while 0/20 did in the wave175 chunk - the slug key is not
invariant across waves, the blob test is (F5).

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The landed subject study (this seat, fill23), added by `ca906839`:
   `studies/git31-wave175-landing-1212.md` - the primary artefact. Its READY
   line names branch `burst/t_261212114916b81898` and sha
   `7facb6d7c0f54def54cca20a7853a85f4e7367ad`; its Check section reports brief
   CHECK `49`, freshness exit 0 and `5093 passed, 4 skipped, 312 xfailed` at
   landing.
2. This file's own predecessor audit for the same seat,
   `studies/git31-wave175-landing-1212.md` F1-F7 - the 11:4xZ cut: lag 191 s,
   allocated band 171-234 s (n=23, median 194 s, mean 201.61 s), commit span
   60 s vs note span 123 s (2.05x), last commit -> first flip 111 s, probe ->
   this-row 158 s, slug resolution 0/20, READY->LANDED bounded <=4137 s.
3. The wave38/wave35/wave32/wave28/wave27 audits for this seat
   (`studies/git31-wave38-landing-1212.md:52-56`, `wave35:53-57,73`,
   `wave32:48-52,163`, `wave28:64,74`, `wave27:212 s`) - the seat's commit->flip
   series 250/229/150/216/212 s, which this cut extends with 155 s.
4. The wave39 audit for this seat,
   `studies/git31-wave39-landing-1212.md:70-96` - the hub-only cut: no wave39
   commit in any ref, so no squash test and no commit->flip leg; the tier scheme
   reused here (G/B/D/gate/absent).
5. The newest sibling audit (git7, fill1 cycle196),
   `studies/git7-wave196-landing-1212.md` - the cut where the brief DID relay
   SEEN+READY 15:21:04Z + sha, so READY->LANDED is a 434 s point value split
   307 s lander wait + 127 s note flush, and the READY sha and LANDED sha are
   siblings of one parent with byte-identical trees. It is the contrast case for
   F3 here and the precedent for the rank-1 lesson.
6. `studies/git1-double-landing-1212.md` - git committer clock kept apart from
   board `done_at`; the git1 double land of this chunk (study row
   `t_26121212224762bcfb` + SL-C row `t_2612121415526e8a49`) is its live case.
7. The row-id filing decode - first 12 digits as YYMMDDHHMMSS UTC - 2026-12-10
   - `tests/test_fill23_claim_to_land_1210.py:147-149`.
8. Code re-read this session: `notes_of` builds `{by, note}` and drops the `at`
   field (`burst/supervisor.py:102-106`); `land_gate.decide` requires a SEEN
   note before the newest READY, no FIX after it, and the READY naming the
   branch head (`superleader/land_gate.py:110-159`).
9. Study freshness checker (60-day tool / 2-year method thresholds),
   `tools/study_freshness_check.py:1-8`.
10. The three non-study commits of this chunk (git20 SL-F, git11 SL-E, git1
    SL-C) and the files they touched
    (`skills/superleader/references/memory-playbook.md`, `verification-landing.md`,
    `loop.md`), read in `git show` this session.

## Method (provenance tiers; freeze times stated)

Every cell is labelled **brief-relayed** (this row's fill12 brief; the hub board
is not in this clone, measured 2026-12-12), **git-measured** (commit objects read
this session), **derived** (row-id first 12 digits as YYMMDDHHMMSS UTC, or stdlib
`datetime` subtraction) or **absent** (searched for, not found; never
interpolated). Two clocks are kept apart throughout: `commit_at` (committer UTC)
and `note_at` (hub LANDED note). Landing equivalence is tested three ways:
`git show` (parent, stat), `git merge-base --is-ancestor`, and blob hash at the
sha vs at HEAD (`git rev-parse <ref>:<path>`). Freeze: clone HEAD `a578f340`
(committer 2026-12-12T15:40:04Z); the brief's probe 2026-12-12T14:35:58Z is the
cohort-side freeze.

## Evidence table (subject row chain + legs; computed 2026-12-12)

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261212114916b81898` | 11:49:16Z | derived (row-id) | id digits `261212114916` as YYMMDDHHMMSS UTC; same decode at `tests/test_fill23_claim_to_land_1210.py:147-149` |
| 2 | Claim / SEEN | absent in clone | absent | greps 2026-12-12: the subject row id occurs in-tree only inside the landed study and this audit's prior cut; hub notes are not in this clone; SEEN's existence is gate-coded (`superleader/land_gate.py:110-159`), its instant is not |
| 3 | READY (at/by/sha) | no hub second in clone and none relayed by this brief; branch + sha named inside the landed study: `burst/t_261212114916b81898` @ `7facb6d7c0f54def54cca20a7853a85f4e7367ad` | absent (second) + partial | `studies/git31-wave175-landing-1212.md` READY line; `notes_of` drops `at` (`burst/supervisor.py:102-106`); the sha object is absent from every ref (see F3) |
| 4 | Landed commit `ca9068394629e4bf59c3726367952c0fe46aceb8` | 14:25:29Z (committer 2026-12-12T09:25:29-05:00) | committer / git-measured | `git show ca906839`: single parent `a02998f4bb3f49bdc3f22367a6b018b3ad1dffee` (the git39 commit of the same chunk), `studies/git31-wave175-landing-1212.md` +421/-0; subject carries seat + row id |
| 5 | LANDED (hub note; brief text "done 14:28:04Z") | 14:28:04Z | hub note / brief-relayed | this row's brief, git31 allocation (`t_261212114916b81898 done 14:28:04Z`) |
| 6 | Chunk position | #8 of 14 commits (14:24:57Z-14:25:49Z, 52 s); #8 of 13 brief-relayed allocated flips; predecessor #7 git39 at 14:25:25Z (gap 4 s), successor #9 git3 at 14:25:33Z (gap 4 s) | git-measured | `git rev-list` replay of the 14-commit chain this session |
| 7 | Seat state after landing | OPEN=0 at probe 14:35:58Z (474 s after the note, 629 s after the commit) | hub / brief-relayed | this row's brief, Intent |
| 8 | First-try? | one mainline commit for the row id in every ref; no FIX note for this row in the brief or the clone; no brief-404 recorded for this row in the brief | brief-relayed + git-measured | `git log --all --grep t_261212114916b81898` returns only `ca90683`; subject study Check `5093 passed, 4 skipped, 312 xfailed` |
| 9 | Separate blocked row (not this row) | none named for git31 in this brief | brief-relayed (absence) | this row's brief, Allocations; absence is not proof of no git31 blocked row cohort-wide |
| 10 | This fill12 row | filed 14:36:55Z (57 s after the probe); branch `burst/t_261212143655ccb723` | derived + git-measured | row-id decode; `git branch --show-current` this session |
| 11 | Repo freeze | HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` = `origin/main`, committer 15:40:04Z | git-measured | `git log -1` this session; the wave191 chunk is an ancestor of it (`merge-base --is-ancestor` exit 0) |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 4) | 9373 s (2h36m13s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 4 -> 5) | 155 s | committer -> hub note | measured |
| filed -> LANDED note (row 1 -> 5) | 9528 s (2h38m48s) | derived -> hub note | measured totals, mixed clocks labelled |
| LANDED note -> probe (row 5 -> 7) | 474 s | hub note -> hub | measured |
| commit -> probe | 629 s | committer -> hub | measured |
| probe -> this row filed | 57 s | hub -> derived | measured |
| READY -> commit / READY -> LANDED | unmeasurable point; bounds 155 s <= x <= 9528 s (the squash postdates READY necessarily; READY postdates filing) | READY second absent | bounded only (F3) |
| chunk commit span (n=14) vs allocated note span (n=13) | 52 s vs 44 s (notes 0.85x commits) | committer -> hub note | measured |
| flush tail: last commit -> first flip | 115 s | committer -> hub note | measured |
| first commit -> first flip | 167 s (= the cohort max lag) | committer -> hub note | measured |
| allocated cohort commit->note lag, n=13 | 153-167 s, median 157 s, mean 158.15 s | committer -> hub note | measured (13 brief note times vs git committer times, 2026-12-12) |
| cohort order | commit order == note order 13/13 for allocated rows; lags are flat with three local upticks (+1, +3, +4 s), not monotone (F2) | both | measured |

### The 14-commit chunk, replayed from git this session

| # | Seat | Row | Commit (git) | Note (brief) | commit->note | File landed |
|---|---|---|---|---|---|---|
| 1 | git40 | t_2612121149286e3089 | 14:24:57Z `5e60a9fb` | 14:27:44Z | 167 s | `studies/git40-wave175-landing-1212.md` +452 |
| 2 | git9 | t_261212120211118680 | 14:25:03Z `196ffa21` | 14:27:46Z | 163 s | `studies/git9-wave176-landing-1212.md` +356 |
| 3 | git1 | t_26121212224762bcfb | 14:25:08Z `b5d8fbce` | 14:27:49Z | 161 s | `studies/git1-wave178-landing-1212.md` +345 |
| 4 | git20 | t_26121214004918acb2 | 14:25:12Z `f7c85d53` | 14:27:52Z | 160 s | `skills/superleader/references/memory-playbook.md` +11/-2 (SL-F, non-study) |
| 5 | git48 | t_261212114938d6996a | 14:25:17Z `d2e16cc0` | 14:27:54Z | 157 s | `studies/git48-wave175-landing-1212.md` +177 |
| 6 | git37 | t_261212114926a6dbc1 | 14:25:22Z `88740004` | 14:27:57Z | 155 s | `studies/git37-wave175-landing-1212.md` +361 |
| 7 | git39 | t_261212120214b20484 | 14:25:25Z `a02998f4` | 14:28:01Z | 156 s | `studies/git39-wave176-landing-1212.md` +323 |
| 8 | **git31 (subject)** | **t_261212114916b81898** | **14:25:29Z `ca906839`** | **14:28:04Z** | **155 s** | **`studies/git31-wave175-landing-1212.md` +421** |
| 9 | git3 | t_2612121202061b5485 | 14:25:33Z `d889597d` | 14:28:07Z | 154 s | `studies/git3-wave176-landing-1212.md` +388 |
| 10 | git28 | t_261212113812a1c210 | 14:25:37Z `bca968f2` | (not in this brief) | (absent) | `studies/git28-wave174-landing-1212.md` +378 |
| 11 | git36 | t_2612121149247b95c1 | 14:25:40Z `048efa94` | 14:28:13Z | 153 s | `studies/git36-wave175-landing-1212.md` +410 |
| 12 | git11 | t_26121214004357aded | 14:25:42Z `eb4a6fcf` | 14:28:18Z | 156 s | `skills/superleader/references/verification-landing.md` +36/-26 (SL-E, non-study) |
| 13 | git1 (2nd row) | t_2612121415526e8a49 | 14:25:45Z `8cce8dce` | 14:28:25Z | 160 s | `skills/superleader/references/loop.md` +6/-6 (SL-C, non-study) |
| 14 | git18 | t_2612121137590f0102 | 14:25:49Z `5dba3bed` | 14:28:28Z | 159 s | `studies/git18-wave174-landing-1212.md` +513 |

Composition of the range `11e01dc7..5dba3bed` (git-measured, same replay):
exactly 14 commits, 11 of them `SL-GOAL study` commits (one studies file each,
all additions) and 3 non-study rule commits (SL-F git20, SL-E git11, SL-C git1);
every one of the 14 is a burst-landed row, 13 of the 14 are allocated in this
fill12 brief (git1 twice, both brief-noted) and 1 (git28, row
`t_261212113812a1c210`, fill16) is not - the 14-row window against the brief's
"twelve seats" is 12 seats + git1's second row + git28. The commit gaps are
2-6 s (13 gaps), so the burst itself is tight. Filing times (row-id decode,
tier D) split into cohorts: git18 11:37:59Z, git28 11:38:12Z (not allocated),
the 11:49Z cohort git31 11:49:16Z, git36 11:49:24Z, git37 11:49:26Z, git40
11:49:28Z, git48 11:49:38Z, the 12:02Z cohort git3 12:02:06Z, git9 12:02:11Z,
git39 12:02:14Z, git1 12:22:47Z, the 14:00Z cohort git11 14:00:43Z, git20
14:00:49Z, and git1's second row 14:15:52Z - so no leg below row 1 is work
time for any row; the subject row sat 9528 s from filing to note.

## Findings

F1. **The landing is on main: ancestry and blob identity verified, three
ways.** `ca9068394629e4bf59c3726367952c0fe46aceb8` sits on the chunk's linear
chain (single parent `a02998f4...`, the git39 commit), adds exactly one file
(`studies/git31-wave175-landing-1212.md`, +421/-0), is an ancestor of HEAD
(`git merge-base --is-ancestor ca906839 HEAD` exit 0, measured 2026-12-12), and
its blob `e38a67255ca1378570b27d70161f1073aeb856f6` is identical at the commit
and at HEAD (`git rev-parse` both refs; `git diff ca906839 HEAD -- <path>`
empty). The study at HEAD is byte-for-byte the study that landed. The same test
was run chunk-wide: all 11 landed study files are blob-identical at their
commit and at HEAD (0 missing), so the cohort is intact.

F2. **Two clocks, a flat band with three upticks: 155 s for this row inside
153-167 s, and the note span inverted.** Subject lag 155 s (14:25:29Z commit ->
14:28:04Z note) sits inside the allocated band 153-167 s (n=13, median 157 s,
mean 158.15 s); git31 is #8 of 14 commits and #8 of 13 brief-relayed flips. The
sequence in commit order is 167, 163, 161, 160, 157, 155, 156, 155, 154, 153,
156, 160, 159 s: flat, not falling - three local upticks of +1 s (git39 after
git37), +3 s (git11 after git36) and +4 s (git1's second row after git11), and
a net -8 s from first to last. The two-span property inverted relative to the
wave175 cut: commits span 52 s while notes span 44 s (notes 0.85x commits),
where wave175 measured 60 s of commits against 123 s of notes (2.05x). What did
not move is the flush tail: last commit -> first flip 115 s here against 111 s
in wave175, and first commit -> first flip 167 s here against 171 s there. So a
per-row lag is (flush tail) + (queue distance from the burst's last commit) +
(position inside the note burst), and the step from one row's lag to the next
equals that row's note gap minus its commit gap - all 12 measurable consecutive
steps recompute exactly that way (e.g. git36 -> git11: note gap 5 s - commit
gap 2 s = the +3 s uptick; git11 -> git1's second row: 7 s - 3 s = the +4 s
uptick; git3 -> git36 across the note-less git28: combined 6 s - 7 s = -1 s).
The upticks are therefore note-stream jitter, not queue reordering, and the same
identity written on the wave175 chunk explains its single 1-s inversion. The
tail is a stable ~111-115 s property of the lander, and this wave's tightening
came from the note stream arriving in one 44 s burst. Seat history
for git31's own subject rows (all commit->flip): 212 s (wave27), 216 s (wave28),
150 s (wave32), 229 s (wave35), 250 s (wave38), 191 s (wave175), 155 s (this
cut) - second-fastest for the seat, 5 s off its best, and non-monotone across
waves. Cohort-wide the band fell 171-234 s -> 153-167 s and its spread narrowed
63 s -> 14 s: the lander got faster per row and more uniform, which is why no
pooled "average landing latency" should be quoted across waves.

F3. **READY->LANDED has no point value here - the same censor as wave175, one
wave after it was measured elsewhere.** The landed study's READY line names both
a branch and a sha (`burst/t_261212114916b81898` @
`7facb6d7c0f54def54cca20a7853a85f4e7367ad`), but that object is absent from
every ref of this clone (`git cat-file -t` returns "could not get object info",
`git branch -a` has no such branch, measured 2026-12-12), and the hub seconds
are dropped by `notes_of` (`burst/supervisor.py:102-106`); this fill12 brief
relays done times only, no READY instants. What is measurable: filed->commit
9373 s and filed->note 9528 s, and the squash necessarily postdates READY, so
155 s <= READY->LANDED <= 9528 s. Reporting a point READY latency for this row
would invent a hub second. The contrast is the git7 wave196 cut, whose fill1
brief DID relay SEEN+READY 15:21:04Z + sha, turning its bound into a 434 s
point (307 s lander wait + 127 s note flush): the field is the whole
difference, and it is one field. This is the eighth consecutive cut for this
seat with the same censor (wave27-wave39, wave175, wave191), so it is a standing
instrumentation gap, not a one-off.

F4. **First-try in evidence, with the caveat labelled.** One mainline commit for
the row id in every ref (`git log --all --grep t_261212114916b81898` returns
only `ca90683`), no FIX note for this row in the brief or the clone, and the
subject study's own Check reporting a green full suite at landing (`5093 passed,
4 skipped, 312 xfailed`, brief CHECK `49`, freshness exit 0). The brief's FIX/
READY context names git15 (claimed+expired, rc125+rc1) and the git30 READY row
awaiting verdict - other rows, not this one. The caveat: a board-side FIX round
that never reached git or this brief would be invisible here for the same reason
F3's READY second is. "First-try" for this row means first-try-in-evidence.

F5. **11 of 11 study-commit subject slugs resolve to real paths; 0/11 landed
files missing; the contrast with the last cut is the point.** Measured this
session across the whole range: for every `SL-GOAL study <slug> [fillNN]`
commit, the slug in the subject maps to the exact `studies/<slug>.md` file the
commit added, and that path exists at HEAD - 11/11 resolve, 0 missing. The
wave175 chunk measured 20/20 study-commit subject slugs resolving to NO path
(its F5), because that cohort's briefs named topics, not files. A lookup keyed
on the commit subject's slug therefore works in one wave and fails in the next:
the slug is decoration that happens to be accurate here, while the row id
(14/14 subjects carry one) and the blob test (F1) are invariant. After a
squash, the row id is the join key and the blob is the content key; the slug is
a hint, never a proof.

F6. **The seat zeroed 474 s after its note, and this row filed 57 s after the
probe.** Note 14:28:04Z, probe 14:35:58Z OPEN=0 for git31, this fill12 row filed
14:36:55Z. The subject row itself had sat 9528 s (2h38m48s) from filing to note
and was drained in a 52 s commit burst, so the zero is a backlog flush, not an
idle seat: the replacement cadence sits inside the probe's own shadow
(57 s here, 158 s in wave175, 54 s in wave196). There is no git31 blocked row
in this brief (F4 row 9), so nothing about this seat's zero is a
blocked-stock artefact. Leader reading: a probe that wants a non-zero seat must
re-read after filing, and a zeroed seat should not be re-allocated before its
replacement row exists.

F7. **Cohort context at the freeze, kept out of the subject's evidence.**
Brief-relayed (this fill12 brief): scoped landed >=848 (cycle191); 1 READY row
(git30) still awaits verdict - cross-checked at freeze 2026-12-12: no
`git30-wave191` study exists in the worktree and `git log --all` has 0 commits
matching `git30-wave191`, consistent with the brief; 18 BURST rows claimed with
brief mirror-404; 17 BURST rows claimed-stuck with agent rc125/rc1/rc0; 7
HELP7-released rows todo unclaimed (pickup pending); git15 fill2 row
claimed+expired (rc125+rc1). Git-measured at freeze: the 14-row window is 12
seats + git1's second row + git28, so git28's row `t_261212113812a1c210` landed
in the same burst this brief does not allocate - whether git28's seat was zeroed
at 14:35:58Z is not brief-relayed here, and a landed `git28-wave174` study is
evidence of a busy seat, not of its open count. Nothing below row 11 of the
evidence table rests on these cohort facts.

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F7.

| Rank | Lesson | Truth | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Carry the newest READY's `at` + sha into the LANDED note (or the fill brief's allocation line) so READY->LANDED is a point value, not a bound.** This cut bounds it to 155 s <= x <= 9528 s because the sha object is absent and this brief relays done times only (F3); the wave196 cut, whose fill1 brief relayed SEEN+READY 15:21:04Z + sha, measured the same leg at 434 s (F3 contrast). The in-repo blocker is one line: `notes_of` drops `at` (`burst/supervisor.py:102-106`). | 5 | 5 | 5 | **5.00** | Do first; one field per row |
| 2 | **Stamp both spans per chunk (commit span, note span) and the flush tail; never quote one pooled lag.** Here 52 s of commits vs 44 s of notes (0.85x) inverts wave175's 60 s vs 123 s (2.05x) while the flush tail held at 115 s vs 111 s, and the per-row band narrowed 171-234 s -> 153-167 s (F2). Two counts per chunk, no new code. | 5 | 5 | 4 | **4.70** | Two counts per chunk |
| 3 | **Audit a landing by row id + blob hash; treat the subject slug as a hint, never a key.** 11/11 slugs resolve in this chunk but 0/20 did in wave175's (F5), and blob identity holds 11/11 (F1). The check is `git show --stat` + `git rev-parse <sha>:<path>` + row-id grep, no new code. | 5 | 5 | 4 | **4.60** | Three git commands per audited row |
| 4 | **Read a seat zero as a flush artefact, not idleness: wait for the replacement row before re-allocating.** The subject row sat 2h38m48s and was drained in 52 s; the seat was OPEN=0 for 474 s and refilled 57 s after the probe (F6; 158 s in wave175, 54 s in wave196). | 4 | 4 | 5 | **4.20** | Zero code; one probe re-read |
| 5 (REJECTED) | **Report a point READY->LANDED latency by reading the READY sha out of the landed study's text.** Refuted by F3: the sha is not an object in any ref here and no hub second exists; any point value is invented. | 1 | 1 | 5 | **1.90** | Do not publish; bounds only |

## First executable builder step (lesson rank 1, as its own row)

- File: `burst/supervisor.py` `notes_of` (the one place that drops `at`,
  lines 102-106) plus a new anchor test in `tests/`. Red first, then green: a
  test builds a row whose events carry `{'by': 'x', 'at': <iso>, 'data':
  {'note': 'READY ...'}}` and asserts `notes_of` keeps the `at` field beside
  `by`/`note` (red today: the field is dropped, measured 2026-12-12); green
  once the field survives, so every consumer of `notes_of` can relay the READY
  instant into the LANDED note and the next fill brief. Then the leader's fill
  brief allocation line carries `READY at + sha` beside each done time.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q` full.

## Sources (dated; reference date 2026-12-12)

Age classes per the brief: tool/data sources within 60 days, method sources
within 2 years; proven date arithmetic flagged in prose and excluded from the
count.

- tool: this row's fill12 brief - 14 rows done 2026-12-12T14:27:44Z-14:28:28Z,
  probe 2026-12-12T14:35:58Z OPEN=0 each, git31 allocation
  `t_261212114916b81898 done 14:28:04Z`, git1's second row
  `t_2612121415526e8a49 done 14:28:25Z`, scoped landed >=848, 1 READY row
  (git30), 18 mirror-404 + 17 claimed-stuck, 7 HELP7-released, git15 fill2
  claimed+expired - 2026-12-12 - row `t_261212143655ccb723` brief (relayed)
- tool: subject landed commit `ca9068394629e4bf59c3726367952c0fe46aceb8`
  (parent, stat, ancestry, blob, chunk replay, slug resolution, cohort lag
  arithmetic) - 2026-12-12 - git object reads this session (this repo)
- tool: landed subject study (READY line with sha `7facb6d7...`, Check `49` /
  freshness exit 0 / suite `5093 passed, 4 skipped, 312 xfailed`) - 2026-12-12
  - `studies/git31-wave175-landing-1212.md` (this repo)
- tool: this seat's prior cut (band 171-234 s n=23 median 194 mean 201.61,
  spans 60 s vs 123 s, flush 111 s, slug resolution 0/20, READY bound <=4137 s)
  - 2026-12-12 - `studies/git31-wave175-landing-1212.md` F1-F7 (this repo)
- tool: the newest sibling audit (READY->LANDED 434 s point with a
  brief-relayed READY instant; tree-equivalence method; scoped landed >=860) -
  2026-12-12 - `studies/git7-wave196-landing-1212.md` (this repo)
- tool: seat lag series (250/229/150/216/212 s) - 2026-12-12 -
  `studies/git31-wave38-landing-1212.md:52-56`, `wave35:53-57,73`,
  `wave32:48-52,163`, `wave28:64,74` (this repo)
- tool: hub-only cut for this seat (tier scheme, no squash possible) -
  2026-12-12 - `studies/git31-wave39-landing-1212.md:70-96` (this repo)
- method: row-id filing encoding - first 12 digits YYMMDDHHMMSS UTC - 2026-12-10
  - `tests/test_fill23_claim_to_land_1210.py:147-149` (this repo)
- tool: `notes_of` keeps `by` + note and drops `at` - 2026-12-12 -
  `burst/supervisor.py:102-106` (this repo)
- tool: `land_gate.decide` requires SEEN before READY, no FIX after, READY names
  the branch head - 2026-12-12 - `superleader/land_gate.py:110-159` (this repo)
- tool: study freshness checker (60-day tool / 2-year method thresholds) -
  2026-12-12 - `tools/study_freshness_check.py:1-8` (this repo)
- tool: the git1 double land and two-clock discipline - 2026-12-12 -
  `studies/git1-double-landing-1212.md` (this repo)

Date subtraction (e.g. 2026-12-12T14:28:04Z - 2026-12-12T14:25:29Z = 155 s) is
proven arithmetic, any age, flagged here and excluded from the count above.

## Check (measured, not claimed; all runs 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git31-wave191-landing-1212.md` -> `61` (exit 0; Done-when 1 >= 5).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git31-wave191-landing-1212.md` -> `dated=16 oldest=2026-12-10
  reference=2026-12-12` (exit 0; no STALE line; 16 >= 5).
- Stand-down (Done-when 0): path absent at build start - direct path check no
  such file, `git log --all -- <path>` 0 commits, worktree glob `*wave191*`
  0 files (measured 2026-12-12, STUDY note above).
- Landing spot-check (measured 2026-12-12): `ca906839...` is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0); blob
  `e38a67255ca1378570b27d70161f1073aeb856f6` identical at `ca906839...` and at
  HEAD (`a578f340...`); `git diff ca906839 HEAD -- <path>` empty; the same blob
  test passed 11/11 for the chunk's landed study files (0 missing).
- Slug resolution spot-check (measured 2026-12-12): 11/11 study-commit subject
  slugs in this chunk resolve to the exact file each commit added and that path
  exists at HEAD (0/11 missing); 14/14 subjects carry a row id; contrast
  `studies/git31-wave175-landing-1212.md` F5 (0/20 in that chunk).
- READY-sha negative (measured 2026-12-12): `git cat-file -t
  7facb6d7c0f54def54cca20a7853a85f4e7367ad` -> "could not get object info";
  `git branch -a` has no `burst/t_261212114916b81898`; hence F3's bound.
- Row-id replay (measured 2026-12-12): `git log --all --grep
  t_261212114916b81898` returns exactly one commit (`ca90683`), the landed one
  (F4 first-try-in-evidence).
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  subject commit->note 155 s; filed->commit 9373 s; filed->note 9528 s;
  note->probe 474 s; commit->probe 629 s; probe->this-row 57 s; chunk commit
  span 52 s, allocated note span 44 s, flush tail (last commit -> first flip)
  115 s, first commit -> first flip 167 s; allocated lags 153-167 s (n=13,
  median 157 s, mean 158.15 s) with upticks +1/+3/+4 s; seat series
  212/216/150/229/250/191/155 s.
- Cohort cross-check at freeze (measured 2026-12-12): `git log --all --oneline |
  grep -c git30-wave191` -> `0` and no `studies/git30-wave191-landing-1212.md`
  in the worktree, consistent with the brief's "1 READY row (git30) still awaits
  verdict".
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 71.13s` (exit 0, measured 2026-12-12 on the final tree with this file in
  it; the baseline run before this file was added was identical in counts
  (`5093 passed, 4 skipped, 312 xfailed`); run seconds vary per run, the
  pass/skip/xfail counts do not).
- `git status` -> only this one studies file added (`opencode.json` is a
  pre-existing harness seat edit, left uncommitted per landed precedent).

## READY

READY burst/t_261212143655ccb723 8186ef6 (branch
`burst/t_261212143655ccb723`; sha `8186ef6` is the commit carrying the complete
study `studies/git31-wave191-landing-1212.md` at READY time, and every commit on
this branch from the FIRST-GO STUDY-note commit `0dd47f2` through the body
commit `eb0b3ad` to the READY/CHECK commits touches only this one file). This
READY line lands in the follow-up commit, the wave35/wave175 precedent: the line
and the sha it names are never the same object. CHECK output is carried above
and repeated on the row note: brief CHECK 61, freshness `dated=16
oldest=2026-12-10 reference=2026-12-12` exit 0, suite `5093 passed, 4 skipped,
312 xfailed`).

## Row handoff note (for row t_261212143655ccb723)

- STUDY (FIRST-GO): ASKS git31 wave191 landing audit (chain, READY->LANDED,
  squash, ranked lesson) -> BEST reuse the seat's two-clock + blob method, now
  with ancestry and blob identity both run and the note span measured shorter
  than the commit span; DATA brief-relayed done 14:28:04Z vs git-measured commit
  14:25:29Z (155 s), cohort band 153-167 s (n=13), READY sha absent so the leg
  is a bound 155-9528 s; PLAN checker runs brief CHECK + freshness + full
  pytest.
- First executable builder step: keep `at` in `notes_of`
  (`burst/supervisor.py:102-106`) and carry READY at + sha into the LANDED note
  / fill brief allocation, so the next cut measures READY->LANDED as a point
  (lesson rank 1).
- Only file changed: `studies/git31-wave191-landing-1212.md` (new).

## FILES

- `studies/git31-wave191-landing-1212.md` (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted per landed precedent
  `studies/git31-wave175-landing-1212.md` and `studies/git7-wave196-landing-1212.md`.