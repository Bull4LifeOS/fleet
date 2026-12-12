# git30 wave192 landing: first flip on BOTH clocks — READY->LANDED 705 s publishable for the first time in the seat's series, commit->note band FALLS 132→122 s, git/hub order concordant 4/4

Slug: `git30-wave192-landing-1212` · Study date: 2026-12-12 · Seat: git30 ·
Subject row: `t_261212113814205b6e` (SL-GOAL study git30-wave174-landing-1212 [fill16],
cycle174 replacements; brief-stated done 2026-12-12T14:42:10Z, first flip of the wave192
window, READY 14:30:25Z) · This row: `t_261212145101341e9e` (SL-GOAL fill4, cycle192
replacements).

FILES: studies/git30-wave192-landing-1212.md (new — this study only)

Stand-down (Done-when 0), measured 2026-12-12 before this write:
`studies/git30-wave192-landing-1212.md` is absent in this worktree (`ls` exit 2) and
`git log --all --oneline -- studies/git30-wave192-landing-1212.md` returns 0 lines, so no
sibling row landed this file first. This seat does not stand down. The pre-existing
unstaged `opencode.json` edit in this worktree is harness seat configuration, never
staged by this row (in-tree precedent: `studies/git19-wave175-landing-1212.md:7-10`,
2026-12-12).

Brief CHECK red first (2026-12-12, before this write): `grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave192-landing-1212.md` exits 2 (no such
file). The measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Brief freeze: leader probe 2026-12-12T14:48:40Z — OPEN=0 for each of the four seats
  this fill4 wave zeroed (git10, git19, git30, git46), brief tier B; 390 s after the
  subject's hub LANDED second.
- Wave window: 5 git rows, hub done 2026-12-12T14:42:10Z-14:42:20Z (10 s, brief tier B);
  git-measured commit chunk 2026-12-12T14:39:58Z-14:40:18Z (20 s, tier G, this run).
- Clone HEAD freeze: `a578f34023ba421cca43e5c79c38cc1c837dca77`, committer
  2026-12-12T15:40:04Z (git, tier G). Audit freeze 2026-12-12T16:51:27Z (`date -u`, tier G).
- Everything below is true only at its stated freeze; the brief's other-open-row context
  (3 READY rows git34/git22/git27 awaiting verdicts; 23 BURST mirror-404 + 11 agent
  rc125/rc1/rc0 claimed-stuck; 7 HELP7-released todo unclaimed; git15 requeued
  14:46:23Z; scoped landed >=853, cycle192) is brief tier B at 14:48:40Z and is quoted,
  not re-measured, except where a later git-visible commit is separately labelled.

## STUDY note (5 parts, FIRST-GO, before the first edit)

The kit preamble names `tools/test_study_door.py` as this note's check; that path does
not exist in this checkout (measured 2026-12-12: `tools/` holds only
`study_freshness_check.py`), so per in-tree precedent
(`studies/git30-wave174-landing-1212.md:10-18`, `studies/git19-wave175-landing-1212.md:19-23`)
the note ships inside the deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill4 git30 allocation: audit git30's own just-landed row
  `t_261212113814205b6e` (brief-stated done 2026-12-12T14:42:10Z, first flip of the wave
  window, READY 14:30:25Z) from hub row/note evidence to dated sources plus one ranked
  conclusion: its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated sources and a ranked
  fleet lesson (first = do first). One new file, this slug; nothing else changes.
- **BEST:** Extend, do not rebuild. The subject's own landed study
  `studies/git30-wave174-landing-1212.md` (commit `1f52054046b2`, 2026-12-12) already
  fixed the blob-proof, tiered-chain, stage-table and two-clocks forms for this seat; this
  wave's commits are present in the clone (unlike wave39, `studies/git30-wave39-landing-1212.md`,
  2026-12-12, 0 `--all --grep` hits), so PASS-ID replay is possible again and the gap this
  study fills is new: (1) the first publishable READY instant in the seat's landing-audit
  series (READY 14:30:25Z arrives with the fill4 brief), hence the first READY->LANDED
  point; (2) a measured 4/4 git/hub order concordance with a falling lag band; (3) the
  pre-commit READY->squash leg (573 s) that no prior cut could see. No new tool.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer 15:40:04Z), audit freeze
  16:51:27Z. Subject commit `1f52054046b2006931eaa7aee98115c40bdf7810`
  (committer/author 2026-12-12T09:39:58-05:00 = 14:39:58Z, author "B4L Fleet"), single
  parent `5dba3be` (git18's wave174 row, committer 14:25:49Z), adds exactly one file
  `studies/git30-wave174-landing-1212.md` (+314/-0), ancestor of HEAD
  (`merge-base --is-ancestor` exit 0), blob `7c3ecf39b719e4c39e12ff16663af92d408133a1`
  identical at the sha and at HEAD, exactly one `--all --grep` hit for the row id. Cohort
  replay: exactly 5 commits sit between `5dba3be` and `19b9c24` in first-parent order
  (14:39:58Z-14:40:18Z) with no interleaving commit; all five are single-file, blob-equal
  at HEAD, one `--grep` hit each. Row-id decodes (first 12 digits as YYMMDDHHMMSS UTC;
  method `tests/test_fill23_claim_to_land_1210.py:144-145`): subject 2026-12-12T11:38:14Z,
  this fill4 row 2026-12-12T14:51:01Z. Hub board notes are not in this clone
  (`.gitignore` keeps `.superleader/` out; `burst/supervisor.py:102-106` drops `at` from
  every note a board consumer reads), so claim/SEEN/READY/FIX seconds are NIC and never
  interpolated — except the READY instant, which this row's brief states and which is
  quoted as tier B.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the subject's identity
  five ways (grep, stat, ancestor, blob, parent) — done in DATA; (3) tabulate the note
  chain with a tier per cell, keeping claim/SEEN NIC and the READY instant tier B;
  (4) compute the legs and split READY->LANDED into READY->squash (573 s) and
  squash->note (132 s); (5) the cohort table: 5-commit drain, git order vs hub order,
  lag band and direction, git13 as the unallocated 5th (evidence only); (6) seat-history
  reading across the wave32/35/38/39/174/192 cuts; (7) ranked conclusion, sources,
  CHECK + freshness + full suite; (8) reader/checker sub-agents for the read-back and the
  run, per the row's working rules.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave192-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated with a tier
  per cell; LANDED second 14:42:10Z (B) with the landing sha identified (G);
  READY->LANDED 705 s computed on stated clocks; >=5 dated sources inside thresholds
  (freshness exit 0); ranked conclusion winner first; `git status` shows only this studies
  file added by this row (the harness `opencode.json` edit unstaged); full suite green
  with its count on the READY note.

## Question

Seat git30's subject row `t_261212113814205b6e` was flipped done at 14:42:10Z on the hub
clock — the first of the wave192 landing window (5 git rows, 14:42:10Z-14:42:20Z) that
zeroed the four allocated seats, OPEN=0 for git30 by the 14:48:40Z probe — and its landed
commit `1f52054046b2` is commit #1 of the 5-commit drain chunk at 14:39:58Z on the git
clock. Which clock was the row on, what is the honest READY->LANDED statement, was it
first-try, and what does the cohort add beyond one row?

Answer, up front: the landing is on main and verified five ways (F1); the row is **first
on both clocks** — #1 of 5 commits (G) and first flip of the hub window (B) — with order
concordant 4/4 on the four allocated rows (F2); **READY->LANDED = 705 s (11 m 45 s), the
first publishable READY instant in this seat's series**, decomposing into a 573 s
READY->squash leg and a 132 s squash->note leg (F3) — 81 % of the latency is the lander's
apply queue, not the note sweep; the row is first-try in every artefact the clone carries
(F4); the drain's commit->note band **falls** 132→122 s across four rows, the opposite
direction to wave175's rising 171→234 s, so lag direction is wave-specific (F5); and the
drain mixes [fill16] and [fill23] row labels 849 s after the previous drain ended, proving
again that drains join by row id, never by wave or fill label (F6).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **git-measured** (commit objects read this session at HEAD
`a578f34`, freeze 16:51:27Z), **brief-relayed** (this row's fill4 brief; the hub board is
not in this clone), **derived** (row-id first 12 digits as YYMMDDHHMMSS UTC, method
`tests/test_fill23_claim_to_land_1210.py:144-145`, or stdlib `datetime` subtraction on
labelled inputs), or **NIC / n/p** (searched for, not found; never interpolated). Two
clocks are kept apart throughout: `commit_at` (committer UTC) and `note_at` (hub LANDED
note). Landing equivalence is tested five ways: `--all --grep` hit count, `git show` stat,
`merge-base --is-ancestor`, blob hash at the sha vs at HEAD, and parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212113814205b6e` (id digits `261212113814`) | 2026-12-12T11:38:14Z | derived (decode; method `tests/test_fill23_claim_to_land_1210.py:144-145`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (hub board not in clone; `.gitignore` `.superleader/`; `burst/supervisor.py:102-106` drops `at`) | Nothing alone — a required gate input, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | READY note (at/by/sha) | at 2026-12-12T14:30:25Z (brief-stated); by the git30 seat (brief allocation, corroborated by the commit subject naming seat git30); sha: the hub note carries it, NIC; the document quote is `READY: branch burst/t_261212113814205b6e, sha on this commit` | B (second) / NIC (sha) / G (document form) | The READY instant this fill4 brief supplies, and a branch name matching the row id with no foreign sha | The exact sha the hub note recorded (NIC); it also cannot prove a FIX did not follow (K05) — see row 8 |
| 4 | Embedded STUDY note in the landed file | present (5-part FIRST-GO note at `studies/git30-wave174-landing-1212.md:10-55`) | G | The landed attempt carried the FIRST-GO note the kit requires | That the door test ran — the kit names `tools/test_study_door.py`, absent in this checkout, and the file itself records that (2026-12-12) |
| 5 | Pre-land seat branch | branch `burst/t_261212113814205b6e` gone (no local ref matches `*381420*`); `git fsck --unreachable --no-reflogs` returns nothing this session | G (absence) | The seat branch was pruned after the squash | The pre-squash tip commit, hence byte-equivalence with the seat's original commit — unverifiable, and unnecessary: the blob matches at the landed sha and at HEAD |
| 6 | Landed commit naming seat git30 + row id | **`1f52054046b2006931eaa7aee98115c40bdf7810`**, exactly one `--all --grep` hit, committer 2026-12-12T14:39:58Z, parent `5dba3be` (git18's wave174 row, 14:25:49Z), one file `studies/git30-wave174-landing-1212.md` +314/-0 | G | The wave192 landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 7 | Squash equivalence of the landed sha | blob `7c3ecf39b719…` identical at `1f52054046b2:studies/git30-wave174-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | G | The study at HEAD is byte-for-byte the study that landed — PASS-ID, not PARTIAL-NOTE | That no later row re-touched the file (each of the 5 rows owns a distinct slug) |
| 8 | FIX round(s) after READY (K05) | none named in the brief; none in clone; the brief's other-open-row FIX/BURST exits are other rows | NIC / B negative | A hold condition with no evidence of firing at the 16:51:27Z freeze | A first-try PASS by itself — see F4 for how the git one-commit count plus the landing-time suite line carry it |
| 9 | Hub LANDED flip | 2026-12-12T14:42:10Z — first flip of the wave window (5 rows, 14:42:10Z-14:42:20Z) | B (brief) | Position on the hub clock; filed->hub 11036 s (derived, F3) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 10 | LANDED note sha | hub-side note not in clone; the identified landing commit is `1f52054046b2` | NIC (note) / G (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 11 | Leader OPEN=0 probe for git30 | 2026-12-12T14:48:40Z, 390 s after row 9 | B | The seat was zeroed by this wave, hence this fill4 study exists | Anything about the subject row's own claim/READY seconds beyond row 3 |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed in 65.05s` (exit 0), recorded in the landed file's READY section; brief CHECK count 83 there | G (in landed blob) | The row landed green on its first try | A count at this clone's HEAD (later commits since) |

Read strictly: rows 6-7 are the strongest facts (G). Row 3's READY instant is brief tier B
and is the only note second this clone can quote; rows 2 and 8's seconds are NIC. No
sentence of the form "READY was posted at HH:MM:SS" is printed from git; the 14:30:25Z
figure is the brief's, quoted and labelled. The 705 s READY->LANDED is derived on
brief-relayed clocks and inherits their tier.

## Legs — both clocks kept apart (derived on labelled inputs, computed 2026-12-12)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> READY (row 1 -> row 3) | 11531 s (3h12m11s) | derived -> hub note (brief) | derived; contains claim wait, brief read and work — unsplittable in clone |
| READY -> landed commit (row 3 -> row 6) | 573 s (9m33s) | hub note (brief) -> committer | derived; the lander's apply-queue leg, invisible to every prior cut |
| commit -> LANDED note (row 6 -> row 9) | 132 s (2m12s) | committer -> hub note (brief) | derived; the sweep leg |
| **READY -> LANDED (total)** | **705 s (11m45s)** | hub note (brief) -> hub note (brief) | **derived — first publishable READY->LANDED in this seat's series** |
| filed -> commit | 10904 s (3h01m44s) | derived -> committer | derived |
| filed -> LANDED note | 11036 s (3h03m56s) | derived -> hub note (brief) | derived; a total, not a work time |
| LANDED note -> leader probe | 390 s (6m30s) | hub note -> hub probe (both brief) | derived |
| commit -> leader probe | 522 s (8m42s) | committer -> hub probe (brief) | derived |
| previous drain's last commit (`5dba3be`, git18, 14:25:49Z) -> subject commit | 849 s (14m09s) | committer -> committer | git-measured; the fill4 drain is a separate drain, not a continuation |

## Cohort — the wave192 drain, 5 commits, contiguous (git-measured; hub seconds brief)

| Pos (git, first-parent) | Seat | Row id | Landed file (slug) | Commit | Committer UTC | Hub LANDED (B) | commit->note (derived) |
|---|---|---|---|---|---|---|---|
| 1 | **git30** | t_261212113814205b6e | `studies/git30-wave174-landing-1212.md` [fill16] | `1f52054046b2` | 14:39:58Z | 14:42:10Z (first flip) | 132 s |
| 2 | git46 | t_2612121149348a7b31 | `studies/git46-wave175-landing-1212.md` [fill23] | `8c062606f8f6` | 14:40:03Z | 14:42:13Z | 130 s |
| 3 | git10 | t_261212114909d31bc6 | `studies/git10-wave175-landing-1212.md` [fill23] | `6179e25c9430` | 14:40:08Z | 14:42:15Z | 127 s |
| 4 | git13 | t_261212113753b89cd0 | `studies/git13-wave174-landing-1212.md` [fill16] | `b92c994dd50a` | 14:40:14Z | n/p (inside the 14:42:10Z-14:42:20Z window, B) | n/p |
| 5 | git19 | t_26121211491168e104 | `studies/git19-wave175-landing-1212.md` [fill23] | `19b9c241b7f4` | 14:40:18Z | 14:42:20Z (last flip) | 122 s |

Readings (git-measured order; hub seconds brief):

1. **Git order and hub order agree 4/4 on the allocated rows.** git30 #1 both clocks; git46
   #2 both; git10 #3 both; git19 #5 both. Position 4 (git13) has no hub second in this
   brief and is bounded by the window, never pointed. This is the first measured
   concordance for this seat since wave38's 21/21 (2026-12-12); wave39 had 0 measurable
   pairs (mirror lag, 0 `--grep` hits, `studies/git30-wave39-landing-1212.md`, 2026-12-12).
2. **The commit->note band falls with position: 132 → 130 → 127 → 122 s (n=4).** The first
   flip pays the largest sweep cost; the span is 10 s. Direction is wave-specific: the
   prior wave175 band rose 171 → 234 s with its *minimum at position 1*
   (`studies/git19-wave175-landing-1212.md`, 2026-12-12). Never carry a direction or a
   median across drains.
3. **The hub window (10 s) is tighter than the commit chunk (20 s).** The lander's notes
   are flipped in one sweep batch after the drain's commits land, so hub order inside a
   drain is partly a sweep artefact; the git clock is the finer instrument and both are
   printed above, never merged.
4. **The drain mixes origin-cycle labels: [fill16] (git30, git13) and [fill23] (git46,
   git10, git19) rows land in one 20 s chunk 849 s after the previous drain ended**, and
   the brief calls the drain wave192 while the rows' own files call themselves wave174 /
   wave175 (2026-12-12). The join key that survives all of this is the row id in the
   commit subject — 5/5 single hits, each landing its own allocated slug, blob-equal at
   HEAD.
5. **Filing decodes cluster: 11:37:53Z-11:49:34Z** (two origin bursts 10-20 s wide,
   ~11 minutes apart), so filed->hub (this row 11036 s) measures filing age, not work
   speed. Do not rank rows by filed->hub inside a drain.
6. **All five rows are first-try on the git clock**: exactly one mainline commit per row
   id, one file each, blob-equal at HEAD, no FIX leg named for any of them in this brief.

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_261212113814205b6e` returns exactly one commit (2026-12-12,
HEAD `a578f34`); `git show` gives one file, `studies/git30-wave174-landing-1212.md`
+314/-0, parent `5dba3be`; `merge-base --is-ancestor` exits 0; the blob
`7c3ecf39b719…` is identical at the landed sha and at HEAD; the commit subject names seat
git30 and the row id. PASS-ID, not PARTIAL-NOTE — the mirror lag that forced wave39's NIC
grading (absence at a 07:54:52Z freeze, 2026-12-12) did not recur for this wave: the
commits are on main by the 15:40:04Z HEAD freeze, bounding the mirror lag for the first
commit at ≤ 3604 s (60 m 4 s) — a ceiling only, not a point (the arrival second itself
was not observed). The wave39 headline (publish the commits) is answered here; the alarm
rule stands.

F2. **First flip on both clocks, with order concordant 4/4.** Commit #1 of the drain at
14:39:58Z (G) and first hub flip at 14:42:10Z (B); the remaining allocated rows keep the
same relative order on both clocks (n=4 pairs, 0 inversions). The prior cut at this seat
(wave174's subject, `studies/git30-wave174-landing-1212.md`, 2026-12-12) was the *last*
flip of its 16-row wave, so first-flip behaviour for git30 was previously unobserved on
either clock in this series.

F3. **READY->LANDED is 705 s — and 573 s of it is pre-commit.** The fill4 brief carries
the READY instant (14:30:25Z, tier B), the first time this seat's landing-audit series has
one: wave32, wave35, wave38 and wave39 all recorded READY as n/p
(`studies/git30-wave38-landing-1212.md:159-165`, `studies/git30-wave39-landing-1212.md`,
2026-12-12). Split: READY->squash 573 s (the lander's apply queue) + squash->note 132 s
(the sweep) = 705 s. 81 % of READY->LANDED is therefore pre-commit work the hub note clock
never shows. Any fleet latency budget built only on commit->note would understate this
row's true wait by 4.3×.

F4. **First-try, evidenced — not asserted.** One mainline commit for the row id (G,
`--grep` = 1 hit); the brief names no FIX round for this row (B negative); the landed
file's own READY section records the suite green at landing with its count
(`5093 passed, 4 skipped, 312 xfailed in 65.05s`, exit 0) and its brief CHECK count 83
(G, in blob). The pre-squash seat tip is absent from the object store, so the *landing-time*
pass count is recoverable only from the file — which is exactly why the count belongs in
the file's READY section, as the subject did.

F5. **The lag band falls; the prior wave's rose.** This drain: 132→130→127→122 s. Wave175:
171→234 s with the minimum at position 1 (`studies/git19-wave175-landing-1212.md`,
2026-12-12). Same fleet, same week, opposite direction. The lesson is not "lag falls"; it
is that direction and width are per-drain properties and must be recomputed each time,
as range + direction, never as one carried-forward median.

F6. **Labels drifted again; row ids did not.** Brief: wave192 / cycle192 / fill4. Commit
subjects: [fill16] and [fill23]. Subject files: wave174 and wave175. All describe the same
five-commit drain, and only the row-id-in-subject join survives (5/5). A census joined on
wave or fill label would have split this drain in half and mis-filed two rows.

F7. **Other open rows at freeze, cited honestly.** The 3 READY rows (git34, git22, git27)
await verdicts at the 14:48:40Z probe (B). Git-side, those seats are *not* idle at the
16:51:27Z audit freeze: later rows from the same seats landed at 15:10:12Z (`c8bdb50`,
git34-wave175), 15:10:19Z (`6f6ed79`, git22-wave174) and 15:10:22Z (`8c049de`,
git27-wave175) (G). Verdicts themselves are hub-side NIC. The 23+11 BURST rows, the 7
HELP7-released todo rows and git15's 14:46:23Z requeue are brief tier B and are evidence
only; scoped landed >=853 (cycle192) is likewise brief-stated.

## Ranked conclusion (first = do first)

1. **Export the READY second with the wave readout, at flip time, row-id keyed** — claim,
   READY at + branch + sha, any FIX/BURST exit, commit sha + committer UTC, hub note
   second. This drain is the proof: the READY instant in the fill4 brief is the *only*
   reason READY->LANDED is publishable here (705 s), after four consecutive seat studies
   that recorded it n/p. With the export, F3's split (573 s apply queue vs 132 s sweep)
   becomes a standing per-row readout instead of a one-wave reconstruction. This is
   rule 2 of the wave38/wave39 series (`studies/git30-wave38-landing-1212.md:196-206`)
   executed first again, now with the READY field named as the load-bearing one.
2. **Join drains by row id + drain window; never by wave or fill label.** Wave192's drain
   mixed [fill16] and [fill23] rows whose files call themselves wave174/wave175; the
   row-id-in-commit-subject join held 5/5 (F6). Print both labels beside any wave claim
   until the lead settles the naming convention fleet-wide.
3. **Recompute the lag band and its direction per drain; report range + direction; never
   rank rows by lag inside one drain.** 132→122 s falling here (F5) vs 171→234 s rising in
   wave175 (2026-12-12) — one fleet, opposite directions. The 849 s inter-drain gap and
   the 20 s/10 s chunk-vs-note spread (cohort reading 3) are drain shapes to report
   alongside.
4. **Keep the mirror-lag alarm as a bound, both sides where possible.** Wave39: ≥61 min
   (absence at freeze). Wave192: ≤60 m 4 s (presence at the 15:40:04Z HEAD freeze). State
   the ceiling and the floor as bounds, never a bare median, and keep the per-drain
   presence/absence check in the readout so a ≥61 min regression alarms (F1).
5. **Verify the READY note's branch and quoted sha against the row id as a standing step.**
   git19's wave175 subject quoted a READY sha that resolved to another row's commit
   (`studies/git19-wave175-landing-1212.md:207`, 2026-12-12); this row's READY document
   form named a branch matching its row id and quoted no foreign sha. Make sha resolution
   part of every note-chain audit, red-first on the foreign-sha case.
6. **Publish first-flip identity on both clocks while commits are present.** Concordance
   4/4 here (F2) vs 0 measurable pairs in wave39. When mirror lag returns, first-flip
   audits degrade to bounds; the readout should carry both clocks so the degradation is
   visible instead of silent.

**Winner: rule 1, executed first** — every other finding here is downstream of the note
export. With READY at/by/sha exported at flip time, rules 2-6 become readouts instead of
replays, and the next drain's READY->LANDED is a looked-up number, not a reconstruction.
Rule 3 is the wave-specific addition this drain forced: the falling band would have been
misfiled as "lag falls with position" had the prior wave's rising band been carried
forward.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill4 brief `t_261212145101341e9e` (git30 allocation: subject row `t_261212113814205b6e` done 2026-12-12T14:42:10Z, first flip; READY 14:30:25Z; 5-row window 14:42:10Z-14:42:20Z; probe 14:48:40Z OPEN=0; 3 READY rows git34/git22/git27; 23+11 BURST rows; 7 HELP7-released; git15 requeued 14:46:23Z; scoped landed >=853) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this session at HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer 15:40:04Z): commit `1f52054046b2` five-way identity, blob equality, 5-commit cohort order, `--grep` hit counts, `fsck` absence, row-id decodes, UTC arithmetic | 2026-12-12 | tool, measured (within 60d) |
| S3 | Subject's landed file `studies/git30-wave174-landing-1212.md` (commit `1f52054046b2`, committer 2026-12-12T14:39:58Z): 5-part FIRST-GO note, READY section (branch `burst/t_261212113814205b6e`, CHECK count 83, suite `5093 passed, 4 skipped, 312 xfailed in 65.05s`), its own wave174 audit of subject `t_261212103418b6c5a3` (commit `39161636312c`, commit->LANDED 152 s, 16th/last flip of 16) | 2026-12-12 | tool (within 60d) |
| S4 | Cohort studies landed in this drain: `studies/git46-wave175-landing-1212.md` (`8c062606f8f6`, 140 lines), `studies/git10-wave175-landing-1212.md` (`6179e25c9430`, 490), `studies/git13-wave174-landing-1212.md` (`b92c994dd50a`, 464), `studies/git19-wave175-landing-1212.md` (`19b9c241b7f4`, 369) — each single-file, blob-equal at HEAD | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git19-wave175-landing-1212.md` (git19, 2026-12-12): first-flip-on-both-clocks form; rising band 171→234 s with minimum at position 1; the READY-sha-resolves-to-another-row hazard at :207 | 2026-12-12 | tool (within 60d) |
| S6 | `studies/git30-wave39-landing-1212.md` (this seat, 2026-12-12): mirror-lag/NIC grading when commits are absent (0 `--grep` hits at the 07:54:52Z freeze); the lag-band-per-wave rule; READY n/p at wave32/35/38/39 | 2026-12-12 | tool (within 60d) |
| S7 | `studies/git30-wave38-landing-1212.md` (this seat, commit `f09ee32a7369`, 2026-12-12T07:10:55Z): PASS-ID method, 21/21 concordance, exported-gate-legs rule (rule 2) | 2026-12-12 | tool (within 60d) |
| S8 | `superleader/land_gate.py` (2026-12-09): `decide()` proof set — newest READY decides, hold on FIX after READY (K05), READY sha prefix-matches head, SEEN in window | 2026-12-09 | tool (within 60d) |
| S9 | `tests/test_fill23_claim_to_land_1210.py:144-145` (2026-12-12): row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method | 2026-12-12 | tool (within 60d) |
| S10 | `burst/KIT_PREAMBLE.txt` (FIRST-GO STUDY-note requirement and its named check; K05) | 2026-12-12 | method (within 2y) |
| S11 | `tools/study_freshness_check.py`: 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-10 | tool (within 60d) |

11 dated sources; tool sources S1-S9 and S11 are within 60 days of 2026-12-12, method
source S10 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) except
the READY instant the fill4 brief states (S1, tier B); nothing hub-side was re-measured in
this clone and no number above rests on an invented timestamp.

## Risks

- The READY instant (14:30:25Z) and every hub second are brief-relayed; if a hub export
  contradicts them, F3's 705 s split and the cohort's lag band must be re-issued, not
  patched silently. The git-measured legs (F1, F2, cohort order) stand on their own.
- The mirror-lag ceiling (≤3604 s) is a bound at the 15:40:04Z HEAD freeze, not a measured
  lag; the arrival second was not observed. Do not quote 60 m as the lag.
- Blob equality proves the landed bytes survive; the pre-squash seat tip is absent from the
  object store, so "the seat branch was squashed losslessly" is inferred from the blob and
  the single commit, not observed directly.
- n=1 subject chain and n=4 order pairs / n=4 lag band: single-drain evidence. The falling
  direction (F5) must be re-checked on the next two drains before being treated as a
  pattern in either direction.
- The wave/fill label drift (F6) is unresolved as a convention: this study asserts only
  that the row-id pair is one landing, and flags the label mismatch for the lead to settle
  fleet-wide.
- Other-open-row states (3 READY rows, 23+11 BURST rows, 7 HELP7-released, git15
  requeued, scoped landed >=853) are brief tier B at 14:48:40Z; the git-visible later
  commits for git34/git22/git27 (F7) say their seats were working, not what verdicts
  resulted.

## FILES

studies/git30-wave192-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave192-landing-1212.md`
  (floor >= 5; measured count on the row note with the READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave192-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this studies file
  added by this row (the pre-existing harness `opencode.json` edit is not staged).

## READY

READY: branch `burst/t_261212145101341e9e`; tip sha on this commit (recorded on the row
note; the supervisor pushes). One new file: `studies/git30-wave192-landing-1212.md`.
CHECK output (measured 2026-12-12): brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave192-landing-1212.md` = 49 >= 5 (floor met); freshness
`python3 tools/study_freshness_check.py studies/git30-wave192-landing-1212.md` exit 0
(`dated=19 oldest=2026-12-09 reference=2026-12-12`, no STALE line); full suite
`python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed in 79.93s`
(exit 0). `git status --porcelain` shows only this studies file added by this row
(the pre-existing unstaged `opencode.json` harness edit is not staged, not mine).