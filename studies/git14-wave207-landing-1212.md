# git14 wave207 landing 2026-12-12: position 5 of 6 commits, 159 s commit->note is the drain's smallest allocated offset, READY->LANDED is a decidable [159 s, 13247 s] — filing age anti-orders the drain 13/15, refill cohort orders it 6/6

Slug: `git14-wave207-landing-1212` · Study date: 2026-12-12 · Seat: git14 ·
Subject row: `t_261212134751faadf2` (SL-GOAL study git14-wave186-landing-1212
[fill18], board done 2026-12-12T17:28:38Z, position 5 of the wave207 window) ·
This row: `t_261212173416c81508` (SL-GOAL fill5b, cycle207 replacements).

FILES: studies/git14-wave207-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured 2026-12-12 at the audit freeze

- `studies/git14-wave207-landing-1212.md` is absent in this worktree
  (`ls` exit 2) and `git log --all --oneline -- studies/git14-wave207-landing-1212.md`
  returns 0 lines, so no sibling row landed this file first. This seat does
  not stand down.
- The subject row's own brief reports a clean landing (done 17:28:38Z), never a
  brief-not-readable / mirror-404 exit for this row, so no BRIEF-MIRROR wait
  applies; the 15 BURST mirror-404 rows in the brief are other rows and are
  cited, not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration, never staged by this row (in-tree precedent:
  `studies/git30-wave207-landing-1212.md:11-17`, 2026-12-12).

Brief CHECK red first (2026-12-12, before this write): `grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave207-landing-1212.md` exits 2
(no such file). The measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Brief freeze: leader probe 2026-12-12T17:31:52Z — OPEN=0 for each of the five
  seats this fill5b wave zeroed (git1, git3, git14, git30, git50), brief tier B;
  3 m 14 s after the subject's hub LANDED second.
- Wave window: 6 git rows, hub done 2026-12-12T17:28:28Z-17:28:40Z (12 s,
  brief tier B); git-measured commit chunk 2026-12-12T17:25:12Z-17:26:16Z (64 s,
  tier M, this run).
- Clone HEAD freeze: `1e04f00098d9a48c3425fa082a5c8f1c335973d5`, committer
  2026-12-12T13:40:28-05:00 = 18:40:28Z (git, tier M). Audit freeze
  2026-12-12T19:16:16Z (`date -u`, tier M).
- The sibling fill5b study `studies/git30-wave207-landing-1212.md` landed as
  commit `c5256c1`, committer 2026-12-12T18:40:22Z (git, tier M) — the
  replacement wave is itself draining while this study is written.
- Everything below is true only at its stated freeze; the brief's other-open-row
  context (1 READY row, git2's second row, awaiting verdict; 15 BURST mirror-404
  claimed-stuck rows; 7 HELP7-released todo unclaimed, runner-loop fault filed to
  engine_helper `t_2612121716471d753e`; scoped landed >=907, cycle207) is brief
  tier B at 17:31:52Z and is quoted, not re-measured, except where a later
  git-visible commit is separately labelled.

## STUDY note (5 parts, FIRST-GO, before the first edit)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`) names `tools/test_study_door.py`
as this note's check; that path does not exist in this checkout (measured
2026-12-12 this run: `find tools tools_dev -name '*study*'` returns only
`study_freshness_check.py`), so per in-tree precedent
(`studies/git30-wave207-landing-1212.md:40-47`, `studies/git14-wave186-landing-1212.md:34-36`,
2026-12-12) the note ships inside the deliverable. It is not claimed that the
named door test passes.

- **ASKS:** fill5b git14 allocation: audit the seat's own just-landed row
  `t_261212134751faadf2` (board done 2026-12-12T17:28:38Z, position 5 of the
  wave207 window) from hub row/note evidence to dated sources plus one ranked
  conclusion: its note chain (claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated sources
  and a ranked fleet lesson (first = do first). One new file, this slug; nothing
  else changes.
- **BEST:** Extend, do not rebuild. The subject's own landed study
  `studies/git14-wave186-landing-1212.md` (commit `0db934b`, 2026-12-12T17:25:59Z)
  already fixed this seat's tier labels, evidence-table, legs and decidable-floor
  forms, and the sibling fill5b study `studies/git30-wave207-landing-1212.md`
  (commit `c5256c1`) already replayed the 6-commit drain. The gaps this study
  fills are new: (1) the wave186 row note left this very row's own LANDED second
  NIC ("LANDED NIC (after this turn)", line 458-459) — this study closes that
  chain with the brief's 17:28:28Z-17:28:40Z window and the identified landing
  sha; (2) the same seat took 197 s at position 12/19 in wave186 and 159 s at
  position 5/6 here, so the offset is shown to be drain composition, not seat
  speed; (3) filing age anti-orders the drain (13 of 15 pairs inverted) while the
  refill cohort orders it exactly (6/6), a join rule neither sibling stated. No
  new tool.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `1e04f00`, audit freeze
  19:16:16Z. Subject commit `0db934be0d916f0a85b93f31bb2f5b0a11f018a5`
  (committer 2026-12-12T12:25:59-05:00 = 17:25:59Z), parent `347a78e` (git50's
  commit, drain position 4), adds exactly one file
  `studies/git14-wave186-landing-1212.md` (+472/-0), ancestor of HEAD
  (`merge-base --is-ancestor` exit 0), blob `10f2d1433075` identical at the sha
  and at HEAD, exactly one `--all --grep` hit for the row id. The pre-squash
  READY sha `b70d72ef9d8ade4ad50d9b7155875527b4adf555` is unreachable
  (`git cat-file -t` fatal, this run) and no branch ref matches it. Cohort
  replay: exactly 6 commits between `6ff5f36` and `17701a6` in first-parent order
  (17:25:12Z-17:26:16Z) with no interleaving commit. Row-id decodes (first 12
  digits as YYYYMMDDHHMMSS UTC; method `tests/test_fill23_claim_to_land_1210.py:144-148`):
  subject 2026-12-12T13:47:51Z, this fill5b row 2026-12-12T17:34:16Z. Hub board
  notes are not in this clone (`.gitignore:8` keeps `.superleader/` out;
  `burst/supervisor.py:102-106` drops `at` from every note a board consumer
  reads), so claim/SEEN/READY seconds are NIC and never interpolated — except
  the hub LANDED seconds and the 17:31:52Z probe, which this row's brief states
  and which are quoted as tier B.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the subject's
  identity five ways (grep, stat, ancestor, blob, parent) — done in DATA; (3)
  tabulate the note chain with a tier per cell, keeping claim/SEEN/READY NIC and
  the hub LANDED seconds tier B; (4) compute the legs and state READY->LANDED as
  the closed bound [159 s, 13247 s] with its decidable floor; (5) the cohort
  table: 6-commit drain, git order vs hub order, the band and the pacing
  identity, and the refill-cohort vs filing-age ordering reading; (6)
  seat-history reading against the wave37/wave174/wave186 cuts; (7) ranked
  conclusion, sources, CHECK + freshness + full suite; (8) reader/checker
  sub-agents for the read-back and the run, per the row's working rules.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave207-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated with
  a tier per cell; LANDED second 17:28:38Z (B) with the landing sha identified
  five ways (M); READY->LANDED stated as the closed bound [159 s, 13247 s] with
  its floor and its hidden gap; >=5 dated sources inside thresholds (freshness
  exit 0); ranked conclusion winner first; every commit this row made touches this one studies
  file only, and `git status --porcelain` then shows nothing but the
  pre-existing unstaged harness `opencode.json` edit, never staged by this row;
  full suite green with its count on the READY note.

## Question

Seat git14's subject row `t_261212134751faadf2` was flipped done at 17:28:38Z on
the hub clock — position 5 of the wave207 landing window (6 git rows,
17:28:28Z-17:28:40Z) that zeroed five seats at the 17:31:52Z probe — and its
landed commit `0db934b` is commit #5 of the 6-commit drain at 17:25:59Z on the
git clock. What is the row's true note chain, what is the honest
READY->LANDED statement, was it first-try, and what does this seat's own
position-5 offset (159 s, the drain's smallest) say about reading a seat by its
lag?

Answer, up front: the landing is on main and verified five ways (F1); the note
chain is complete except the three hub-side seconds, which stay NIC — claim,
SEEN, READY at (F2); **READY->LANDED is a closed, decidable bound [159 s,
13247 s]** whose floor is the commit->note lag, because the READY ships inside
the landed blob (F3); the row is **first-try** in every artefact the clone
carries — one commit, no FIX exit, in-blob suite green at landing (F4); the
159 s is **drain composition, not seat speed** — the same seat took 197 s at
position 12/19 in wave186, and both numbers fall out of the pacing identity
(F5); and the drain's order is set by **refill cohort (6/6), not filing age
(13/15 inversions)** (F6). The load-bearing rule is unchanged for the third
consecutive cut on this seat: stamp one clock line per landed row at landing
(F7).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured: commit objects read this session at
HEAD `1e04f00`, freeze 19:16:16Z), **B** (brief-relayed: this row's fill5b
brief; the hub board is not in this clone), **D** (derived: row-id first 12
digits as YYYYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:144-148`,
or stdlib `datetime` subtraction on labelled inputs), or **NIC / n/p** (searched
for, not found; never interpolated). Two clocks are kept apart throughout:
`commit_at` (committer UTC) and `note_at` (hub LANDED note). Landing equivalence
is tested five ways: `--all --grep` hit count, `git show` stat,
`merge-base --is-ancestor`, blob hash at the sha vs at HEAD, and parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212134751faadf2` (id digits `261212134751`) | 2026-12-12T13:47:51Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py:144-148`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim note | second n/p | NIC (hub board not in clone; `.gitignore:8`; `burst/supervisor.py:102-106` drops `at`) | Nothing alone — a required gate input, not evidence it occurred | That a worker/lead saw the row, or when |
| 3 | SEEN / BURST / mirror notes | absent from clone | NIC | Nothing — named, not interpolated | Any brief-404 / mirror-lag interval (none reported for this row in the brief, B) |
| 4 | STUDY note (FIRST-GO) embedded in the landed artefact | present (5-part note at `studies/git14-wave186-landing-1212.md:15-81`) | M (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the door test ran — the kit names `tools/test_study_door.py`, absent in this checkout |
| 5 | READY note (at/by/sha) | at n/p; by the git14 seat; branch `burst/t_261212134751faadf2`, sha `b70d72ef9d8ade4ad50d9b7155875527b4adf555` (in-artefact line 472 of the landed file) | NIC (at) / M (document); sha unreachable (`git cat-file -t` fatal, this run) | The row self-flagged READY with a named branch sha **inside the landed blob**, so READY at or before the landed commit — the floor in F3 | The exact READY second, the note author, the live branch head it named |
| 6 | FIX round(s) after READY (K05) | none named in this brief; none in clone; the brief's other-open-row FIX/BURST exits are other rows | NIC / B negative | No hold condition fired for this row at the 19:16:16Z freeze | A first-try PASS by itself — see F4 for the one-commit count plus the in-blob suite line |
| 7 | Landed commit naming seat git14 + row id | **`0db934be0d916f0a85b93f31bb2f5b0a11f018a5`**, exactly one `--all --grep` hit, committer 2026-12-12T17:25:59Z, parent `347a78e` (drain position 4), one file `studies/git14-wave186-landing-1212.md` +472/-0 | M | The wave207 landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `10f2d1433075` identical at `0db934b:studies/git14-wave186-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — PASS-ID, not PARTIAL-NOTE | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | Pre-land seat branch | branch `burst/t_261212134751faadf2` gone (no local or remote-tracking ref matches `*134751*` or `*b70d72*`); the READY-named sha is unreachable | M (absence) | The seat branch was pruned after the squash | The pre-squash tip commit, hence byte-equality vs the dead branch — NIC (E5 shape) |
| 10 | Hub LANDED flip | 2026-12-12T17:28:38Z — position 5 of the wave window (6 rows, 17:28:28Z-17:28:40Z) | B (brief); corroborated as an in-tree artefact by `studies/git30-wave207-landing-1212.md:191` | Position on the hub clock; commit->note 159 s (D, F3) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `0db934b` | NIC (note) / M (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed` (exit 0); brief CHECK `73`; freshness exit 0 (`dated=12 oldest=2026-12-10 reference=2026-12-12`) — recorded in the landed file's row note (`studies/git14-wave186-landing-1212.md:463-466`) | M (in blob) | The row landed green, and pre-land FIX-rounds would have shown as second commits or a hold — none exist | A count at this clone's HEAD (later commits since) |
| 13 | Leader OPEN=0 probe for git14 | 2026-12-12T17:31:52Z, 194 s after row 10 | B | The seat was zeroed by this wave, hence this fill5b study exists | Anything about the subject row's own claim/READY seconds beyond row 5 |
| 14 | Audit freeze for this study | HEAD `1e04f00`, committer 18:40:28Z; freeze 19:16:16Z | M | The state every M cell above was read at | Any hub-side state after 17:31:52Z |

Read strictly: rows 7-8 are the strongest facts (M). Row 5's READY second is NIC
and its document form is all the clone pins; no sentence of the form "READY was
posted at HH:MM:SS" is printed from git. Row 10's 17:28:38Z is the brief's,
quoted and labelled, and the same second appears as an in-tree artefact in the
sibling's cohort table — that corroborates the file's existence, not the hub
clock.

## Legs — both clocks kept apart (derived on labelled inputs, computed 2026-12-12)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> landed commit (row 1 -> row 7) | 13088 s (3h38m08s) | D -> committer | D; contains claim wait, brief read and work — unsplittable in clone |
| commit -> LANDED note (row 7 -> row 10) | **159 s (2m39s)** | committer -> hub note (B) | D; exact commit->note lag; the drain's smallest allocated offset |
| READY -> landed commit | n/p, in [0 s, 13088 s] | hub note (NIC) -> committer | NIC interior; READY at or before the commit (in-blob, row 5) and at or after filing (row 1) |
| **READY -> LANDED (total)** | **[159 s, 13247 s] (3h40m47s)** | hub note (NIC) -> hub note (B) | **closed derived bound** — floor from commit->note (F3); ceiling from filed->LANDED |
| filed -> LANDED note | 13247 s (3h40m47s) | D -> hub note (B) | D; a total, not a work time |
| LANDED note -> leader probe | 194 s (3m14s) | hub note -> hub probe (both B) | D |
| commit -> leader probe | 353 s (5m53s) | committer -> hub probe (B) | D |
| filed -> leader probe | 13441 s (3h44m01s) | D -> hub probe (B) | D |
| commit -> clone HEAD committer (18:40:28Z) | 4469 s (1h14m29s) | committer -> committer | M-derived; a mirror-lag ceiling only, not a point — the sibling freeze `3f18a1a` (committer 18:06:03Z, 2404 s after the commit) already held this commit, tightening the ceiling to 2404 s (40m04s) |

The **159 s is not READY->LANDED**. It is the sweep leg after the lander's
squash commit, decomposing as 17 s (commit -> drain end, 17:26:16Z) + 142 s
(drain end -> hub note). The true READY->LANDED is 159 s plus the unmeasured
pre-commit wait, which is >= 0 s and in the clone bounded above by the 13088 s
filed->commit leg. Printing 159 s as the latency would understate the row's wait,
exactly the error the prior cut named (`studies/git19-wave175-landing-1212.md:276`
via `studies/git30-wave207-landing-1212.md:180-181`).

## Cohort — the wave207 drain, 6 commits, contiguous (M; hub seconds B)

| Pos (git, first-parent) | Seat | Row id | Landed artefact | Commit | Committer UTC | Hub LANDED (B) | commit->note (D) | filed (D) | filing rank |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git30 | t_261212145101341e9e | `studies/git30-wave192-landing-1212.md` [fill4] | `f50c841` | 17:25:12Z | 17:28:28Z (first flip) | 196 s | 14:51:01Z | 4th oldest |
| 2 | git3 | t_26121214364640b281 | `studies/git3-wave191-landing-1212.md` [fill12] | `c56f438` | 17:25:22Z | 17:28:30Z | 188 s | 14:36:46Z | 5th oldest |
| 3 | git1 | t_26121215153649f807 | `docs/next_rows/G-c14-held-breakthrough-count.md` [SL-PLAN] | `fd86a4e` | 17:25:33Z | 17:28:32Z | 179 s | 15:15:36Z | youngest |
| 4 | git50 | t_2612121348136867f0 | `studies/git50-wave186-landing-1212.md` [fill18] | `347a78e` | 17:25:48Z | 17:28:35Z | 167 s | 13:48:13Z | 3rd oldest |
| 5 | **git14** | **t_261212134751faadf2** | `studies/git14-wave186-landing-1212.md` [fill18] | `0db934b` | 17:25:59Z | 17:28:38Z | **159 s** | 13:47:51Z | 2nd oldest |
| 6 | git2 | t_261212134745b89ca7 | `studies/git2-wave186-landing-1212.md` [fill18] | `17701a6` | 17:26:16Z | n/p (inside 17:28:28Z-17:28:40Z) | [132, 144] s | 13:47:45Z | oldest |

Readings (git-measured order; hub seconds brief):

1. **Git order and hub order agree 5/5 on the five allocated rows** — git30 #1
   both clocks, git3 #2, git1 #3, git50 #4, git14 (#5) this study's subject;
   git2's exact hub second is NIC, bounded by the 12 s window (its commit is
   last, so its lag is in [132, 144] s). The subject's landing sha is the child
   of git50's commit in first-parent order, which anchors its position
   independently of any clock.
2. **The commit->note band falls with position: 196 -> 188 -> 179 -> 167 -> 159 s
   (n=5 exact).** Position 5 takes the drain's smallest allocated offset. Under
   order-preserving clocks, lag_i = (drain_end - commit_i) + (hub_i - drain_end),
   so the band falls by the allocated commit span (47 s) minus the allocated hub
   span (10 s) = 37 s; observed 196 - 159 s, exactly 37 s. The identity is the
   sibling's (F5 there); this study's subject is its smallest-offset witness.
3. **Refill cohort orders the drain exactly; filing age anti-orders it.** Commit
   order is fill4 -> fill12 -> SL-PLAN -> fill18 (x3): 0 of 6 cohort inversions.
   Filing age inverts 13 of 15 position pairs — the three oldest-filed rows
   (13:47:45Z-13:48:13Z) are the last three commits, and the youngest-filed row
   (15:15:36Z) is commit #3. A census or queue ranked by filed age inside this
   drain would have ordered it backwards.
4. **The drain joins by readiness, not filing or wave label.** Cohort labels:
   [fill4], [fill12], [SL-PLAN], [fill18] (x3); study files call themselves
   wave192 / wave191 / wave186; the brief calls the drain wave207. Only the
   row-id-in-subject join survives (6/6 single hits).
5. **All six rows are first-try on the git clock** — exactly one mainline commit
   per row id, one file each, no FIX leg named for any of them in this brief.

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_261212134751faadf2` returns exactly one commit (this
session, HEAD `1e04f00`); `git show` gives one file,
`studies/git14-wave186-landing-1212.md` +472/-0, parent `347a78e`;
`merge-base --is-ancestor` exits 0; the blob `10f2d1433075` is identical at the
landed sha and at HEAD; the commit subject names seat git14 and the row id.
PASS-ID, not PARTIAL-NOTE — the mirror lag that forced wave39's NIC grading
(`studies/git30-wave39-landing-1212.md` via
`studies/git30-wave207-landing-1212.md:229-240`) did not recur: the commit was
already in the clone at the sibling's freeze (`3f18a1a`, committer 18:06:03Z),
bounding this wave's mirror lag at <= 2404 s (40m04s) — a ceiling only.

F2. **The chain is complete except the three hub-side seconds, which stay NIC.**
Filed 13:47:51Z (D); claim, SEEN and the READY second are not in the clone
(`.gitignore:8`; `burst/supervisor.py:102-106` drops `at`) and are named NIC, not
interpolated. What the clone does pin is stronger than last cycle's cut had: the
READY's **document form** — branch `burst/t_261212134751faadf2` and tip sha
`b70d72ef...` — ships inside the landed blob's last line (line 472), and the
pre-squash branch and sha are both gone, so the READY existed at or before the
commit and cannot be byte-compared against the dead branch (E5 shape). The
LANDED note's own text is NIC; its sha is pinned by five-way identity.

F3. **READY->LANDED is a closed, decidable bound [159 s, 13247 s].** The READY
line ships inside the landed blob, so the content was READY-flagged at or before
the landed commit (17:25:59Z, M) — exactly the argument the subject's own study
made decidable for the *previous* row (floor >= 197 s,
`studies/git14-wave186-landing-1212.md:254-267`, 321-328). The flip is 159 s
after that commit. Since READY cannot precede filing (13:47:51Z, D), the total
is closed: [159 s, 13247 s]. This closes the subject row's own open gap: its row
note left "LANDED NIC (after this turn)" for itself (line 458-459) — the second
arrived 159 s after the commit it had already made, supplied by the next cycle's
brief. The pre-commit wait inside the bound (<= 13088 s) is the one leg still
unmeasured; a point quote of 159 s would hide it.

F4. **First-try, evidenced — not asserted.** One mainline commit for the row id
(M, `--grep` = 1 hit); the brief names no FIX round for this row (B negative);
the landed file's own row note records the suite green at landing with its count
(`5093 passed, 4 skipped, 312 xfailed`, exit 0), its brief CHECK `73` and its
freshness pass (M, in blob, lines 463-466). No FIX/404 second appears in the
clone for this row, and the landing-time pass count is recoverable only from the
file — which is exactly why the count belongs in the file, as the subject did.

F5. **159 s is drain composition, not seat speed — the same seat took 197 s one
cycle earlier.** In wave186's 19-commit drain this seat's row sat at position 12
of 19 with a 197 s commit->note (mid-late in a 190-224 s tapering band); in
wave207's 6-commit drain it sits at position 5 of 6 with 159 s (the smallest
allocated offset). Both fall out of the pacing identity: the offset is
(drain_end - commit_i) + (hub_i - drain_end), so a seat's number moves with its
queue position and the drain's spans, and the first flip pays the largest sweep
cost while the last-allocated flip pays the smallest. Cross-drain seat-speed
rankings built on offsets compare drain shapes, not seats.

F6. **Order the drain by refill cohort, never by filing age.** 0 of 6 cohort
inversions (fill4 -> fill12 -> SL-PLAN -> fill18) against 13 of 15 filing-age
inversions; the three oldest-filed rows drain last. This is the join rule the
sibling's reading 5 left implicit ("do not rank rows by filed->hub inside a
drain"): the positive form is to order and join by refill cohort plus row id,
and to print both labels beside any wave claim until the naming convention is
settled fleet-wide. The within-cohort order of the fill18 tail (youngest-filed
first, n=3) is unexplained — claim seconds are NIC — and is reported as such,
not smoothed.

F7. **Other open rows at freeze, cited honestly.** The brief's 1 READY row
(git2's second row) awaits a verdict at the 17:31:52Z probe (B); git2's seat is
therefore not idle, and its drain commit `17701a6` is evidence only. The 15
BURST mirror-404 claimed-stuck rows, the 7 HELP7-released todo rows (runner-loop
fault filed to engine_helper `t_2612121716471d753e`) and scoped landed >=907
(cycle207) are brief tier B at 17:31:52Z and are not re-measured here. The
sibling fill5b study landed mid-audit (`c5256c1`, committer 18:40:22Z, M), which
is the replacement wave draining while this study is written.

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing** — READY note time, branch
   sha, landed sha + clocks, LANDED note time, chain position, artefact kind —
   in the landing pass snapshot loop (`superleader/landing_process.py`
   `process_queue`, def :973, snapshot loop :983-1015; per-row `RowResult`
   :347-366 carries row/branch/sha but no timestamp, read in the subject's cut)
   with a test asserting the fields are emitted per row (red first, then green).
   This is this seat's rule 1 for the third consecutive cut (wave174 lines
   306-317, wave186 lines 372-384, now) and the cost datum is new: this cycle
   could close its subject's chain only because a *sibling's brief* carried the
   LANDED second, and the subject's READY->LANDED is still a bound.
2. **Report drain position + both spans beside any offset; never rank a seat by
   its lag across drains.** This seat: 197 s at position 12/19 (wave186) -> 159 s
   at position 5/6 (wave207), both fully explained by lag_i = (drain_end -
   commit_i) + (hub_i - drain_end) and the allocated spans (47 s commit, 10 s
   hub, 37 s band fall). Publish position, commit span and hub span; the band
   becomes arithmetic and the first-flip "slowness" reading dies.
3. **Join and order drains by row id + refill cohort; never by filing age.**
   Wave207: 0/6 cohort inversions vs 13/15 filing-age inversions (F6), with a
   mixed [fill4]/[fill12]/[SL-PLAN]/[fill18] drain and wave192/wave191/wave186
   file labels under one "wave207" brief label.
4. **Quote READY->LANDED as a decidable floor with its hidden gap named.** This
   row: >= 159 s, closed at [159 s, 13247 s] (F3); the pre-commit wait (<= 13088
   s) is the unmeasured gap; the LANDED second is brief tier B. A latency budget
   built on commit->note understates the wait by the whole apply queue.
5. **Verify the landed sha five ways before any chain cell is written** —
   `--grep` count, stat, ancestor, blob equality, parent — as done here for
   `0db934b` (F1). The READY-named pre-squash sha stays NIC (cat-file fatal), so
   first-try rests on the one-commit count plus the in-blob suite line, both
   named.

**Winner: rule 1, executed first** — every other finding here is downstream of
the note export. With READY at/by/sha and the LANDED second exported at flip
time, rules 2-4 become readouts instead of replays: the next drain's
READY->LANDED is a looked-up number, the band is arithmetic from the exported
spans, and the sibling-brief borrowing that closed this cycle's chain
disappears.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill5b brief `t_261212173416c81508` (git14 allocation: subject row `t_261212134751faadf2` done 2026-12-12T17:28:38Z; 6 rows 17:28:28Z-17:28:40Z; probe 17:31:52Z OPEN=0 on five seats; 1 READY row git2 second row; 15 BURST mirror-404; 7 HELP7-released; engine_helper `t_2612121716471d753e`; scoped landed >=907) | 2026-12-12 | brief-stated (within 60d) |
| S2 | Git replay this session at HEAD `1e04f00` (committer 18:40:28Z), audit freeze 19:16:16Z: five-way identity of `0db934b`, blob equality, cohort order, `--grep` hit counts, `cat-file` absence of `b70d72ef...`, row-id decodes, UTC arithmetic | 2026-12-12 | measured (within 60d) |
| S3 | Subject's landed file `studies/git14-wave186-landing-1212.md` (commit `0db934b`, committer 2026-12-12T17:25:59Z): 5-part FIRST-GO note (lines 15-81), evidence table E1-E9, latency floor (lines 254-267, 321-328), ranked conclusion (lines 370-407), row note for `t_261212134751faadf2` (lines 443-472) with READY line 472 and CHECK outputs lines 463-466 | 2026-12-12 | tool (within 60d) |
| S4 | Sibling fill5b study `studies/git30-wave207-landing-1212.md` (commit `c5256c1`, committer 2026-12-12T18:40:22Z): independent in-tree cohort table naming this subject row, sha `0db934b`, committer 17:25:59Z and hub 17:28:38Z (line 191); the pacing identity and the READY->LANDED bound form (lines 163-181, 274-287) | 2026-12-12 | tool (within 60d) |
| S5 | Cohort commits landing beside the subject: `f50c841`, `c56f438`, `fd86a4e`, `347a78e`, `17701a6` (first-parent order `6ff5f36..17701a6`, 17:25:12Z-17:26:16Z, this session) | 2026-12-12 | measured (within 60d) |
| S6 | `studies/git14-wave174-landing-1212.md` (this seat, 2026-12-12): flat band 149-155 s (n=16), undecidable bound sign (lines 224-233), rule 1 (lines 306-317) | 2026-12-12 | tool (within 60d) |
| S7 | `studies/git14-wave37-landing-1212.md` (this seat, 2026-12-12): drift 493->274 s with pace cause (lines 220-226); the undecidable-bound form lines 250-259 | 2026-12-12 | tool (within 60d) |
| S8 | `studies/git19-wave175-landing-1212.md` (2026-12-12, via S4:174-181): rising band 171->234 s; never relabel commit->note as READY latency | 2026-12-12 | tool (within 60d) |
| S9 | `superleader/land_gate.py:110-159` (2026-12-09): `decide()` proof set — newest READY decides, FIX after READY holds, READY sha prefix-matches head | 2026-12-09 | tool (within 60d) |
| S10 | `superleader/landing_process.py:973, 983-1015, 347-366` (2026-12-10, read via S3): the snapshot loop that rule 1 extends; `RowResult` carries no timestamp | 2026-12-10 | tool (within 60d) |
| S11 | `tests/test_fill23_claim_to_land_1210.py:144-148` (2026-12-12): row-id first-12-digits YYYYMMDDHHMMSS UTC filing-decode method | 2026-12-12 | method (within 2y) |
| S12 | `burst/supervisor.py:102-106` (2026-12-12): `notes_of` drops note `at`, so note seconds are NIC in this clone; `.gitignore:8` keeps `.superleader/` out | 2026-12-12 | tool (within 60d) |
| S13 | `burst/KIT_PREAMBLE.txt:17, 29` (2026-12-12): FIRST-GO STUDY-note requirement and its named check; K05 | 2026-12-12 | method (within 2y) |
| S14 | `tools/study_freshness_check.py` (2026-12-10): 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-10 | tool (within 60d) |

14 dated sources; tool sources S2-S10, S12, S14 are within 60 days of
2026-12-12, method sources S11, S13 within 2 years. Hub note seconds
(claim/SEEN/READY) are absent (NIC) except the hub LANDED seconds and the probe
the fill5b brief states (S1, tier B); nothing hub-side was re-measured in this
clone and no number above rests on an invented timestamp.

## Risks

- The READY second is NIC; [159 s, 13247 s] is a closed bound, not a point, and
  its floor rests on the READY shipping inside the landed blob. If a hub export
  contradicts the floor, F3 and rule 4 must be re-issued, not patched silently.
- The five allocated hub seconds are brief tier B; git2's exact hub second is
  NIC. The 5/5 concordance stands on the five allocated pairs, not on git2.
- n=1 subject chain, n=6 cohort commits and n=5 exact lag pairs. The pacing
  identity is arithmetic under order-preserving clocks; the claim that the band
  fall is not seat speed is an inference from positions and spans, not a replay
  of the lander's internals.
- The within-cohort order of the fill18 tail (youngest-filed first, n=3) is
  unexplained — claim seconds are NIC — and is reported as such.
- Other-open-row states (1 READY row, 15 BURST mirror-404, 7 HELP7-released,
  engine_helper fault, scoped landed >=907) are brief tier B at 17:31:52Z; the
  git-visible drain and the sibling's mid-audit landing (`c5256c1`) are the only
  later work this audit read.
- The mirror-lag ceiling (<= 2404 s at the sibling freeze, <= 4469 s at this
  freeze) bounds when the clone carried the commit, not when the hub flipped.

## FILES

studies/git14-wave207-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave207-landing-1212.md`
  — red first (exit 2, no file), green count 42 carried on the READY note below
  (floor >= 5); the count includes the freshness summary line the READY note
  carries, so it is re-measured after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git14-wave207-landing-1212.md`
  — exit 0, summary carried on the READY note (pasting it here would add dated
  lines and inflate the brief grep count, per the subject's own CHECK note,
  `studies/git14-wave186-landing-1212.md:434-441`).
- Full suite: `python3 -m pytest -q` — last line carried on the READY note; no
  test reads `studies/*.md` (grep `tests/`, this session), so the count is
  invariant to this file's own READY-line edits.
- `git status --porcelain` — shows only the pre-existing unstaged harness
  `opencode.json` edit, which is not this row's; every commit this row made
  touches this one studies file only (`git show --stat`, per commit).

## READY

READY: branch `burst/t_261212173416c81508`; evidence commit: the first commit
that adds this file — its sha is recorded on the line below after the commit,
and on the row note (the supervisor pushes). One new file:
`studies/git14-wave207-landing-1212.md`.

- Evidence commit: `3e166d468e82e431e34bfdd241c01ada2ecb77c3` (first commit
  adding this file; the final commit re-states this READY line only)

CHECK output (measured 2026-12-12, re-run after the final restatement): brief
CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git14-wave207-landing-1212.md` = 42 (exit 0, floor >= 5); freshness
`python3 tools/study_freshness_check.py studies/git14-wave207-landing-1212.md`
= exit 0, `dated=27 oldest=2026-12-09 reference=2026-12-12`; full suite
`python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed in
85.90s` (exit 0; counts identical on both runs — first run 91.10s, second
85.90s — duration is run-variable, counts are not). `git status --porcelain`
shows only the pre-existing unstaged harness `opencode.json` edit, never staged
by this row; every commit this row made touches this one studies file only.