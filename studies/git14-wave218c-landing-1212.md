# git14 wave218c landing 2026-12-12: a 2-commit, 2-seat-zeroing wave — READY->LANDED is a decidable [130 s, 8577 s], both rows first-try, and seat-zeroing fires per seat on OPEN=0, never on drain size

Slug: `git14-wave218c-landing-1212` · Study date: 2026-12-12 · Seat: git14 ·
Subject row: `t_261212173416c81508` (SL-GOAL fill5b, cycle207 replacements —
this seat's own just-landed row, board done 2026-12-12T19:57:13Z, **first
flip** of the 2-row wave) · Landing wave sibling: `t_26121217004707623f`
(git11, SL-X I-s03, done 2026-12-12T19:57:16Z) · This row:
`t_2612122000539ec22a` (SL-GOAL fill2c, cycle218c replacements).

FILES: studies/git14-wave218c-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured 2026-12-12 at the audit freeze

- `studies/git14-wave218c-landing-1212.md` is absent in this worktree
  (`ls` exit 2) and `git log --all --oneline -- studies/git14-wave218c-landing-1212.md`
  returns 0 lines, so no sibling row landed this file first. This seat does
  not stand down.
- The subject row's own landing is clean (one mainline commit, no FIX exit
  named anywhere in this brief or the clone); this row's fill2c brief is
  readable and names no brief-not-readable / mirror-404 exit for this seat,
  so no BRIEF-MIRROR wait applies. The BURST mirror-404 claimed-stuck rows in
  the brief are other rows and are cited, not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration, never staged by this row (same edit recorded in-tree by
  the subject's own cut, `studies/git14-wave207-landing-1212.md:20-22`).

Brief CHECK red first (2026-12-12, before this write): `grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave218c-landing-1212.md` exits 2
(no such file). The measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Landing wave, hub clock: both rows flipped done inside a 3 s window —
  `t_261212173416c81508` at 2026-12-12T19:57:13Z (first flip) and
  `t_26121217004707623f` at 2026-12-12T19:57:16Z (brief tier B).
- Leader recount after the wave: 19:58Z-class, OPEN=0 on each of the two
  seats the wave zeroed (brief tier B; the exact second is not stated, so it
  stays minute-class throughout).
- Clone HEAD freeze: `6f0e39b2f01fd88e70151e5482db515a58e287a1`, committer
  2026-12-12T20:40:25Z (git, tier M). Audit freeze 2026-12-12T21:22Z
  (`date -u`, tier M).
- My own row filed 2026-12-12T20:00:53Z (row-id decode, tier D) — 3 m 40 s
  after the first flip, which is why this study exists.
- Everything below is true only at its stated freeze. The brief's other
  open-row context (BURST mirror-404 claimed-stuck rows; the git13
  HELP7-released row claimed with no SEEN yet; scoped landed >=954, cycle218;
  the fill's stated restore target open >=50 and every-seat >=1) is brief
  tier B at the 19:58Z-class recount and is quoted, not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`) names `tools/test_study_door.py`
as this note's check; that path does not exist in this checkout (measured
2026-12-12 this run: `find tools tools_dev -name '*study*'` returns only
`study_freshness_check.py`), so per in-tree precedent
(`studies/git14-wave207-landing-1212.md:49-57`, `studies/git30-wave207-landing-1212.md:40-47`,
2026-12-12) the note ships inside the deliverable. It is not claimed that the
named door test passes.

- **ASKS:** fill2c git14 allocation: audit this seat's own just-landed row
  `t_261212173416c81508` (board done 2026-12-12T19:57:13Z, first flip of the
  2-row wave that zeroed git14 and git11) from hub row/note evidence to dated
  sources plus one ranked conclusion: its note chain (claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs
  FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do
  first). One new file, this slug; nothing else changes.
- **BEST:** Extend, do not rebuild. The subject row's own landed artefact
  `studies/git14-wave207-landing-1212.md` (commit `132342f`, committer
  2026-12-12T19:55:03Z) already fixed this seat's tier labels, evidence-table,
  legs, pacing-identity and decidable-bound forms, and it landed the previous
  landing wave's audit. What this cut adds that no sibling holds: (1) the
  wave is the smallest a landing drain can be — 2 commits, 2 seats zeroed —
  so the per-seat (OPEN=0) vs per-wave reading of seat-zeroing is decidable
  here for the first time on this seat; (2) the first flip of this wave is
  NOT the slowest row (130 s vs the sibling's 131 s), which falsifies
  "first flip always pays the largest sweep" and leaves the pacing identity
  as the only correct reading; (3) both rows — a 437-line study and a +2/-2
  doc edit — were first-try, so diff size is shown not to drive pipeline
  latency or FIX risk; (4) the subject row's own READY->LANDED closes as a
  decidable bound for the third consecutive cut on this seat. No new tool.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `6f0e39b` (committer
  2026-12-12T20:40:25Z), audit freeze 21:22Z. Subject commit
  `132342f46d16fbd73b92eaa3fc06207e61f20564` (committer
  2026-12-12T14:55:03-05:00 = 19:55:03Z), parent `d1f2902` (git36's fill10
  row, committer 19:40:50Z), adds exactly one file
  `studies/git14-wave207-landing-1212.md` (+437/-0), ancestor of HEAD
  (`merge-base --is-ancestor` exit 0), blob `95f761a2997123` identical at the
  sha and at HEAD, exactly one `--all --grep` hit for the subject row id.
  Sibling commit `ffdeb99eb05e0425ba9d9b46070f48a7be41deff` (committer
  19:55:05Z), parent `132342f` (so the two rows are contiguous in
  first-parent order: 132342f then ffdeb99), one file
  `skills/superleader/references/delegation-briefs.md` (+2/-2). The
  pre-squash READY sha `3e166d468e82e431e34bfdd241c01ada2ecb77c3` is
  unreachable (`git cat-file -t` fatal, this run) and no branch ref matches
  it or the subject's branch name — both seat branches were pruned after the
  squash. Row-id decodes (first 12 digits as YYYYMMDDHHMMSS UTC; method
  `tests/test_fill23_claim_to_land_1210.py:144-148`): subject
  2026-12-12T17:34:16Z, wave sibling 2026-12-12T17:00:47Z, this fill2c row
  2026-12-12T20:00:53Z. Hub board notes are not in this clone
  (`.gitignore:8` keeps `.superleader/` out; `burst/supervisor.py:102-106`
  drops `at` from every note a board consumer reads), so claim/SEEN/READY
  seconds are NIC and never interpolated — except the two hub LANDED seconds
  and the 19:58Z-class recount, which this row's brief states and which are
  quoted as tier B.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the
  subject's identity five ways (grep, stat, ancestor, blob, parent) — done in
  DATA; (3) tabulate the note chain with a tier per cell, keeping
  claim/SEEN/READY NIC and the hub LANDED second tier B; (4) compute the legs
  and state READY->LANDED as the closed bound [130 s, 8577 s] with its
  decidable floor; (5) the 2-commit cohort table: git order vs hub order, the
  band and the pacing identity, and the per-seat zeroing reading; (6)
  seat-history reading against the wave174/wave186/wave207 cuts; (7) ranked
  conclusion, sources, CHECK + freshness + full suite; (8) reader/checker
  sub-agents for the read-back and the run, per the row's working rules.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave218c-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell; LANDED second 19:57:13Z (B) with the landing sha
  identified five ways (M); READY->LANDED stated as the closed bound
  [130 s, 8577 s] with its floor and its hidden gap; >=5 dated sources inside
  thresholds (freshness exit 0); ranked conclusion winner first; every commit
  this row made touches this one studies file only, and
  `git status --porcelain` then shows nothing but the pre-existing unstaged
  harness `opencode.json` edit, never staged by this row; full suite green
  with its count on the READY note.

## Question

Seat git14's subject row `t_261212173416c81508` was flipped done at 19:57:13Z
on the hub clock — the first flip of a 2-row wave (git14 then git11,
19:57:16Z) that zeroed both seats at the 19:58Z-class recount — and its landed
commit `132342f` is commit #1 of that 2-commit drain at 19:55:03Z on the git
clock. What is the row's true note chain, what is the honest READY->LANDED
statement, was it first-try, and what does the smallest possible landing wave
say about reading seat-zeroing and a seat's lag?

Answer, up front: the landing is on main and verified five ways (F1); the note
chain is complete except the three hub-side seconds, which stay NIC — claim,
SEEN, READY at (F2); **READY->LANDED is a closed, decidable bound
[130 s, 8577 s]** whose floor is the commit->note lag, because the READY ships
inside the landed blob (F3); the row is **first-try** in every artefact the
clone carries — one mainline commit, no FIX exit, in-blob suite green at
landing (F4); seat-zeroing is a **per-seat OPEN=0 trigger, not a drain-size
event** — a 2-commit wave zeroed exactly the 2 seats it covered, and the
first flip was not the slowest row (130 s vs 131 s), so the pacing identity,
not "first flip pays most", is the only correct band reading (F5); and both
rows, a 437-line study and a +2/-2 doc edit, were first-try, so **diff size
drives neither latency nor FIX risk** (F6). The load-bearing rule is unchanged
for the fourth consecutive cut on this seat: stamp one clock line per landed
row at landing (F7).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured: commit objects read this session at
HEAD `6f0e39b`, freeze 21:22Z), **B** (brief-relayed: this row's fill2c brief;
the hub board is not in this clone), **D** (derived: row-id first 12 digits as
YYYYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:144-148`,
or stdlib `datetime` subtraction on labelled inputs), or **NIC / n/p**
(searched for, not found; never interpolated). Two clocks are kept apart
throughout: `commit_at` (committer UTC) and `note_at` (hub LANDED note).
Landing equivalence is tested five ways: `--all --grep` hit count,
`git show` stat, `merge-base --is-ancestor`, blob hash at the sha vs at HEAD,
and parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212173416c81508` (id digits `261212173416`) | 2026-12-12T17:34:16Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py:144-148`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim note | second n/p | NIC (hub board not in clone; `.gitignore:8`; `burst/supervisor.py:102-106` drops `at`) | Nothing alone — a required gate input, not evidence it occurred | That a worker/lead saw the row, or when |
| 3 | SEEN / BURST / mirror notes | absent from clone | NIC | Nothing — named, not interpolated | Any brief-404 / mirror-lag interval (none reported for this row in the brief, B) |
| 4 | STUDY note (FIRST-GO) embedded in the landed artefact | present (5-part note at `studies/git14-wave207-landing-1212.md:49-116`) | M (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the door test ran — the kit names `tools/test_study_door.py`, absent in this checkout |
| 5 | READY note (at/by/sha) | at n/p; by the git14 seat; branch `burst/t_261212173416c81508`, sha `3e166d468e82e431e34bfdd241c01ada2ecb77c3` (in-artefact line 425 of the landed file) | NIC (at) / M (document); sha unreachable (`git cat-file -t` fatal, this run) | The row self-flagged READY with a named branch sha **inside the landed blob**, so READY at or before the landed commit — the floor in F3 | The exact READY second, the note author, the live branch head it named |
| 6 | FIX round(s) after READY (K05) | none named in this brief; none in clone; the brief's other-open-row FIX/BURST exits are other rows | NIC / B negative | No hold condition fired for this row at the 21:22Z freeze | A first-try PASS by itself — see F4 for the one-commit count plus the in-blob suite line |
| 7 | Landed commit naming seat git14 + row id | **`132342f46d16fbd73b92eaa3fc06207e61f20564`**, exactly one `--all --grep` hit, committer 2026-12-12T19:55:03Z, parent `d1f2902` (drain position 0 of 2), one file `studies/git14-wave207-landing-1212.md` +437/-0 | M | This wave's landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `95f761a2997123` identical at `132342f:studies/git14-wave207-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — PASS-ID, not PARTIAL-NOTE | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | Pre-land seat branch | branch `burst/t_261212173416c81508` gone (no local or remote-tracking ref matches `*173416*` or `*3e166d*`); the READY-named sha is unreachable | M (absence) | The seat branch was pruned after the squash | The pre-squash tip commit, hence byte-equality vs the dead branch — NIC (E5 shape) |
| 10 | Hub LANDED flip | 2026-12-12T19:57:13Z — **first flip** of the 2-row wave (sibling at 19:57:16Z) | B (brief) | Position on the hub clock; commit->note 130 s (D, F3) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `132342f` | NIC (note) / M (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed` (exit 0) — recorded in the landed file's row note (`studies/git14-wave207-landing-1212.md:433`); the same counts reproduce at this clone's HEAD (S12) | M (in blob) | The row landed green, and pre-land FIX-rounds would have shown as second commits or a hold — none exist | A count at an arbitrary later commit (run-variable duration only) |
| 13 | Leader OPEN=0 probe for git14 | 19:58Z-class, exact second not stated | B | The seat was zeroed by this wave, hence this fill2c study exists | The probe's exact second, or anything about the subject row's own claim/READY seconds beyond row 5 |
| 14 | Audit freeze for this study | HEAD `6f0e39b`, committer 20:40:25Z; freeze 21:22Z | M | The state every M cell above was read at | Any hub-side state after 19:58Z |

Read strictly: rows 7-8 are the strongest facts (M). Row 5's READY second is NIC
and its document form is all the clone pins; no sentence of the form "READY was
posted at HH:MM:SS" is printed from git. Row 10's 19:57:13Z is the brief's,
quoted and labelled; the sibling second 19:57:16Z comes from the same brief.
Hub-side note seconds are never interpolated.

## Legs — both clocks kept apart (derived on labelled inputs, computed 2026-12-12)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> landed commit (row 1 -> row 7) | 8447 s (2h20m47s) | D -> committer | D; contains claim wait, brief read and work — unsplittable in clone |
| commit -> LANDED note (row 7 -> row 10) | **130 s (2m10s)** | committer -> hub note (B) | D; exact commit->note lag; the wave's first-flip offset |
| READY -> landed commit | n/p, in [0 s, 8447 s] | hub note (NIC) -> committer | NIC interior; READY at or before the commit (in-blob, row 5) and at or after filing (row 1) |
| **READY -> LANDED (total)** | **[130 s, 8577 s] (2h22m57s)** | hub note (NIC) -> hub note (B) | **closed derived bound** — floor from commit->note (F3); ceiling from filed->LANDED |
| filed -> LANDED note | 8577 s (2h22m57s) | D -> hub note (B) | D; a total, not a work time |
| LANDED note -> leader probe | [47 s, 106 s] (probe minute-class only) | hub note -> hub probe (both B) | D; bounded because the brief states the probe as 19:58Z-class without a second |
| commit -> leader probe | [177 s, 236 s] | committer -> hub probe (B) | D |
| filed -> leader probe | [8624 s, 8683 s] | D -> hub probe (B) | D |
| commit -> clone HEAD committer (20:40:25Z) | 2722 s (45m22s) | committer -> committer | M-derived; a mirror-lag ceiling only, not a point |

The **130 s is not READY->LANDED**. It is the sweep leg after the lander's
squash commit, decomposing as 2 s (commit -> drain end, 19:55:05Z) + 128 s
(drain end -> hub note). The true READY->LANDED is 130 s plus the unmeasured
pre-commit wait, which is >= 0 s and in the clone bounded above by the 8447 s
filed->commit leg. Printing 130 s as the latency would understate the row's
wait, exactly the error the prior cut named (`studies/git14-wave207-landing-1212.md:194-200`).

## Cohort — the wave218c drain, 2 commits, contiguous (M; hub seconds B)

| Pos (git, first-parent) | Seat | Row id | Landed artefact | Commit | Committer UTC | Hub LANDED (B) | commit->note (D) | filed (D) |
|---|---|---|---|---|---|---|---|---|
| 1 | **git14** | **t_261212173416c81508** | `studies/git14-wave207-landing-1212.md` [fill5b] | `132342f` | 19:55:03Z | 19:57:13Z (first flip) | **130 s** | 17:34:16Z |
| 2 | git11 | t_26121217004707623f | `skills/superleader/references/delegation-briefs.md` [SL-X I-s03] | `ffdeb99` | 19:55:05Z | 19:57:16Z | 131 s | 17:00:47Z |

Readings (git-measured order; hub seconds brief):

1. **Git order and hub order agree 2/2** — the subject's commit is the direct
   parent of the sibling's (`git log -1 --format=%P ffdeb99` = `132342f`), so
   git14's position is anchored in the object graph, not on any clock; the hub
   flips match that order (19:57:13Z before 19:57:16Z).
2. **The band is flat, not tapering: 130 s -> 131 s (spread 1 s).** Under the
   pacing identity lag_i = (drain_end - commit_i) + (hub_i - drain_end), with
   drain_end 19:55:05Z: position 1 = 2 s allocation + 128 s hub sweep = 130 s;
   position 2 = 0 s allocation + 131 s = 131 s. The commit span (2 s) is
   smaller than the hub span (3 s), so the later position nets 1 s MORE. In
   the wave207 drain (6 commits, 64 s commit span, 10 s hub span) the same
   identity produced the falling band 196 -> 159 s. **The direction of the
   band is decided by which span is larger; "the first flip pays the largest
   sweep" is a coincidence of large commit spans, not a rule.**
3. **Both seats zeroed by a 2-commit wave.** The leader recount is per seat
   (OPEN=0 each); a drain of two rows zeroed exactly the two seats it covered
   and left every other seat's count untouched, per the brief's framing. The
   refill trigger (this fill2c study) fired on seat state, not on wave size:
   seat-zeroing is an OPEN=0 event per seat, never a drain-size event.
4. **Both rows first-try on the git clock** — exactly one mainline commit per
   row id (`--all --grep` = 1 each), one file each, no FIX leg named for
   either in this brief.
5. **The cohort mixes kinds under one wave label**: a 437-line landing study
   and a +2/-2 reference-doc edit, labelled [fill5b] and [SL-X I-s03],
   reported by one wave218c brief. Only the row-id-in-subject join survives
   (2/2 single hits).

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_261212173416c81508` returns exactly one commit (this
session, HEAD `6f0e39b`); `git show` gives one file,
`studies/git14-wave207-landing-1212.md` +437/-0, parent `d1f2902`;
`merge-base --is-ancestor` exits 0; the blob `95f761a2997123` is identical at
the landed sha and at HEAD; the commit subject names seat git14 and the row
id. PASS-ID, not PARTIAL-NOTE — the mirror lag that forced wave39's NIC
grading did not recur, and this wave's smallest possible size (2 commits,
2 s apart) makes the mirror-lag ceiling the tightest this seat has recorded:
the commit was already in the clone by the HEAD committer freeze (20:40:25Z),
bounding mirror lag at <= 2722 s (45m22s).

F2. **The chain is complete except the three hub-side seconds, which stay
NIC.** Filed 17:34:16Z (D); claim, SEEN and the READY second are not in the
clone (`.gitignore:8`; `burst/supervisor.py:102-106` drops `at`) and are named
NIC, not interpolated. What the clone does pin is the READY's **document
form** — branch `burst/t_261212173416c81508` and tip sha `3e166d468e82...` —
which ships inside the landed blob's last line (line 425), and both the
pre-squash branch and sha are gone, so the READY existed at or before the
commit and cannot be byte-compared against the dead branch (E5 shape). The
LANDED note's own text is NIC; its sha is pinned by five-way identity.

F3. **READY->LANDED is a closed, decidable bound [130 s, 8577 s].** The READY
line ships inside the landed blob, so the content was READY-flagged at or
before the landed commit (19:55:03Z, M) — the same floor argument the subject
row itself used for its own subject (`studies/git14-wave207-landing-1212.md:264-274`).
The flip is 130 s after that commit. Since READY cannot precede filing
(17:34:16Z, D), the total is closed: [130 s, 8577 s]. This closes the subject
row's own open gap for a second consecutive cycle: the row that audited
wave207's READY->LANDED as a bound had its own READY->LANDED closed by this
cycle's brief, and the [130 s, 8577 s] form is now the seat's third
consecutive decidable closure. The pre-commit wait inside the bound
(<= 8447 s) is the one leg still unmeasured; a point quote of 130 s would
hide it.

F4. **First-try, evidenced — not asserted.** One mainline commit for the row
id (M, `--grep` = 1 hit); the brief names no FIX round for this row (B
negative); the landed file's own row note records the suite green at landing
with its count (`5093 passed, 4 skipped, 312 xfailed`, exit 0, in-blob line
433), and the identical counts reproduce at this clone's HEAD (S12), so the
landing-time pass line is corroborated by a later independent run rather than
recalled. No FIX/404 second appears in the clone for this row.

F5. **Seat-zeroing is per-seat (OPEN=0), and the band direction is decided by
the span sizes — not by drain size or flip position.** A 2-commit drain zeroed
exactly the 2 seats it covered at a per-seat recount, and the refill (this
study) fired from seat state. Meanwhile the first flip was the FASTER row
(130 s vs 131 s): the commit span (2 s) is smaller than the hub span (3 s),
which inverts the wave207 reading where a 64 s commit span against a 10 s hub
span made the first flip the slowest. Two consequences: (a) drain size
carries no information about how many seats are zeroed — count seats with
OPEN=0; (b) a seat's lag across drains cannot be ranked without both spans,
because lag_i = (drain_end - commit_i) + (hub_i - drain_end) and either span
can dominate.

F6. **Diff size drives neither latency nor FIX risk.** The wave's two rows
were a 437-line study (+437/-0) and a +2/-2 doc edit; both were first-try,
both took ~130-131 s commit->note, and neither drew a hold. The pipeline cost
is the sweep, not the diff: triaging FIX risk or latency expectations from
change size would have predicted the opposite ordering and been wrong in both
directions.

F7. **Other open rows at freeze, cited honestly.** The BURST mirror-404
claimed-stuck rows, the git13 HELP7-released row (claimed, no SEEN yet —
evidence only), scoped landed >=954 (cycle218) and the fill's stated open
>=50 / every-seat >=1 restore target are brief tier B at the 19:58Z-class
recount and are not re-measured here. This row's own brief is readable, so no
BRIEF-MIRROR wait applies to this seat.

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing** — READY note time,
   branch sha, landed sha + clocks, LANDED note time, chain position, artefact
   kind — in the landing pass snapshot loop (`superleader/landing_process.py`
   `process_queue`, def :973, snapshot loop :983-1015; per-row `RowResult`
   :347-366 carries row/branch/sha but no timestamp, read at HEAD `6f0e39b`
   this session) with a test asserting the fields are emitted per row (red
   first, then green). This is this seat's rule 1 for the **fourth**
   consecutive cut (wave174 lines 306-317, wave186 lines 372-384, wave207
   lines 315-330, now) and the cost datum repeats for the fourth time: this
   cycle could close its subject's chain only because the NEXT cycle's brief
   (fill2c) carried the LANDED second, and the subject's READY->LANDED is
   still a bound, not a point.
2. **Read seat-zeroing per seat (OPEN=0), never through drain size; read the
   band through the pacing identity, never through flip position.** This
   wave: 2 commits zeroed 2 seats (F5); the first flip was the faster row
   (130 s vs 131 s) because the commit span (2 s) is smaller than the hub
   span (3 s). Publish per-seat OPEN counts at the recount and both drain
   spans beside any offset; the band then becomes arithmetic and the
   "first-flip-is-slowest" reading dies with it.
3. **Do not triage latency or FIX risk by diff size.** +437/-0 and +2/-2
   behaved identically this wave (F6): both first-try, both ~130-131 s. The
   sweep dominates; size-based triage inverts on small drains.
4. **Quote READY->LANDED as a decidable floor with its hidden gap named.**
   This row: >= 130 s, closed at [130 s, 8577 s] (F3); the pre-commit wait
   (<= 8447 s) is the unmeasured gap; the LANDED second is brief tier B. A
   latency budget built on commit->note understates the wait by the whole
   apply queue.
5. **Verify the landed sha five ways before any chain cell is written** —
   `--grep` count, stat, ancestor, blob equality, parent — as done here for
   `132342f` (F1). The READY-named pre-squash sha stays NIC (cat-file fatal),
   so first-try rests on the one-commit count plus the in-blob suite line,
   both named.

**Winner: rule 1, executed first** — every other finding here is downstream of
the note export. With READY at/by/sha and the LANDED second exported at flip
time, rules 2-4 become readouts instead of replays: the next drain's
READY->LANDED is a looked-up number, the band is arithmetic from the exported
spans, and the next-cycle-brief borrowing that has now closed this seat's
chain four cycles running disappears.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill2c brief `t_2612122000539ec22a` (git14 allocation: subject row `t_261212173416c81508` done 2026-12-12T19:57:13Z, first flip; git11 row `t_26121217004707623f` done 2026-12-12T19:57:16Z; 19:58Z-class recount OPEN=0 on both seats; BURST mirror-404 claimed-stuck rows; git13 HELP7-released row claimed no SEEN; scoped landed >=954, cycle218; restore target open >=50 / every-seat >=1) | 2026-12-12 | brief-stated (within 60d) |
| S2 | Git replay this session at HEAD `6f0e39b` (committer 2026-12-12T20:40:25Z), audit freeze 21:22Z: five-way identity of `132342f`, blob equality `95f761a2997123`, parent chain `d1f2902` -> `132342f` -> `ffdeb99`, `--grep` hit counts, `cat-file` absence of `3e166d468e82...`, row-id decodes, UTC arithmetic | 2026-12-12 | measured (within 60d) |
| S3 | Subject's landed file `studies/git14-wave207-landing-1212.md` (commit `132342f`, committer 2026-12-12T19:55:03Z): 5-part FIRST-GO note (lines 49-116), evidence table (lines 154-178), legs (lines 180-200), cohort (lines 202-238), findings F1-F7 (lines 240-311), ranked conclusion (lines 313-350), READY note (lines 418-437) with in-blob sha `3e166d4` (line 425) and the in-blob suite line (line 433) | 2026-12-12 | tool (within 60d) |
| S4 | Sibling wave commit `ffdeb99` (git11 SL-X I-s03 row `t_26121217004707623f`): one file `skills/superleader/references/delegation-briefs.md` +2/-2, committer 2026-12-12T19:55:05Z, parent `132342f` | 2026-12-12 | measured (within 60d) |
| S5 | `tests/test_fill23_claim_to_land_1210.py:144-148` (read at HEAD this session): row-id first-12-digits YYYYMMDDHHMMSS UTC filing-decode method | 2026-12-12 | method (within 2y) |
| S6 | `burst/supervisor.py:102-106` and `.gitignore:8` (read at HEAD this session): `notes_of` drops note `at`, and `.superleader/` is gitignored, so hub note seconds are NIC in this clone | 2026-12-12 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt:17, 29` (read at HEAD this session): FIRST-GO STUDY-note requirement and its named check; K05 | 2026-12-12 | method (within 2y) |
| S8 | `tools/study_freshness_check.py` (read at HEAD this session): 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-12 | tool (within 60d) |
| S9 | `superleader/landing_process.py:973, 983-1015, 347-366` (read at HEAD `6f0e39b` this session): the snapshot loop that rule 1 extends; `RowResult` carries no timestamp | 2026-12-12 | tool (within 60d) |
| S10 | `superleader/land_gate.py:110-159` (read at HEAD this session): `decide()` proof set — newest READY decides, FIX after READY holds, READY sha prefix-matches head | 2026-12-12 | tool (within 60d) |
| S11 | This seat's prior cuts: `studies/git14-wave174-landing-1212.md` (flat band 149-155 s, n=16; rule 1 lines 306-317), `studies/git14-wave186-landing-1212.md` (197 s at position 12/19; rule 1 lines 372-384), `studies/git14-wave207-landing-1212.md` (falling band 196->159 s, n=5; rule 1 lines 315-330) | 2026-12-12 | tool (within 60d) |
| S12 | Baseline full-suite run at HEAD `6f0e39b` before any edit this row made: `5093 passed, 4 skipped, 312 xfailed` (exit 0) — identical counts to the subject's in-blob landing-time line (S3), corroborating it from a separate run | 2026-12-12 | measured (within 60d) |

12 dated sources; tool sources S2-S4, S6, S8-S12 are within 60 days of
2026-12-12, method sources S5, S7 within 2 years. Hub note seconds
(claim/SEEN/READY) are absent (NIC) except the two hub LANDED seconds and the
19:58Z-class probe the fill2c brief states (S1, tier B); nothing hub-side was
re-measured in this clone and no number above rests on an invented timestamp.

## Risks

- The READY second is NIC; [130 s, 8577 s] is a closed bound, not a point, and
  its floor rests on the READY shipping inside the landed blob. If a hub
  export contradicts the floor, F3 and rule 4 must be re-issued, not patched
  silently.
- Both hub LANDED seconds are brief tier B and the probe is minute-class, so
  the [47 s, 106 s] note->probe leg is a bound; git and hub order agree 2/2
  on n=2, which is the smallest possible confirming sample.
- n=1 subject chain, n=2 cohort commits. The claim that diff size drives
  neither latency nor FIX risk (F6) is an inference from one pair, reported as
  such, not smoothed into a rule.
- The flat-band reading (F5) rests on the pacing identity, which is
  arithmetic under order-preserving clocks; it is not a replay of the
  lander's internals.
- Other-open-row states (BURST mirror-404, git13 HELP7-released no-SEEN,
  scoped landed >=954, open >=50 target) are brief tier B at the 19:58Z-class
  recount; the git-visible drain is the only later work this audit read.
- The mirror-lag ceiling (<= 2722 s) bounds when the clone carried the
  commit, not when the hub flipped.

## FILES

studies/git14-wave218c-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave218c-landing-1212.md`
  — red first (exit 2, no file), green count carried on the READY note below
  (floor >= 5); the count includes the freshness summary line the READY note
  carries, so it is re-measured after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git14-wave218c-landing-1212.md`
  — exit 0, summary carried on the READY note (pasting it here would add
  dated lines and inflate the brief grep count, per the subject's own CHECK
  note, `studies/git14-wave207-landing-1212.md:407-410`).
- Full suite: `python3 -m pytest -q` — last line carried on the READY note; no
  test reads `studies/*.md` (grep `tests/`, this session — the tests that name
  `studies/` paths reference only their own row's file), so the count is
  invariant to this file's own READY-line edits.
- `git status --porcelain` — shows only the pre-existing unstaged harness
  `opencode.json` edit, which is not this row's; every commit this row made
  touches this one studies file only (`git show --stat`, per commit).

## READY

READY: branch `burst/t_2612122000539ec22a`; evidence commit: the first commit
that adds this file — its sha is recorded on the line below after the commit,
and on the row note (the supervisor pushes). One new file:
`studies/git14-wave218c-landing-1212.md`.

- Evidence commit: `e70289f4d673cf3bd5b9f68c63611162694a4496` (first commit
  adding this file; the final commit re-states this READY line only)

CHECK output (measured 2026-12-12, re-run after the final restatement): brief
CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git14-wave218c-landing-1212.md` = 38 (exit 0, floor >= 5); freshness
`python3 tools/study_freshness_check.py studies/git14-wave218c-landing-1212.md`
= exit 0, `dated=18 oldest=2026-12-12 reference=2026-12-12`; full suite
`python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed in
85.64s` (exit 0; counts identical on three runs — `103.71s`, `94.38s`,
`85.64s` — duration is run-variable, counts are not, and they match the
subject's own in-blob landing-time line). `git status
--porcelain` shows only the pre-existing unstaged harness `opencode.json`
edit, never staged by this row; every commit this row made touches this one
studies file only.