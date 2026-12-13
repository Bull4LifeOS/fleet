# git30 wave247 landing 2026-12-13: git30's fill11 row t_2612122219358f9217 lands last of the 21 relayed seats yet its READY->LANDED 987 s is the wave minimum (784 s queue + 203 s sweep) — READY-FIFO 209/0/1-tie while filing age is chance 105/210, and 11357 s (92.0%) of filed->LANDED accrued before READY

Slug: `git30-wave247-landing-1212` · Study date: 2026-12-13 · Seat: git30 ·
Subject row: `t_2612122219358f9217` (SL-GOAL fill11, cycle231 replacements —
this seat's own just-landed row, hub done 2026-12-13T01:45:19Z, **21st and
last relayed flip** of the wave247 sweep) · This row:
`t_261213015210923074` (SL-GOAL fill21, cycle247 replacements, filed
2026-12-13T01:52:10Z decoded).

FILES: studies/git30-wave247-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git30-wave247-landing-1212.md` was absent in this worktree
  (`ls` exit 2, this run) and `git log --all --oneline --
  studies/git30-wave247-landing-1212.md` returned 0 lines, so no sibling row
  landed this file first. `ls studies | grep -c wave247` = 0 this run; each
  seat keeps its own slug, so no collision and this seat does not stand down.
- The subject row's landing is clean: exactly one commit subject names its
  row id in the clone (`--format=%H %s --grep` = 1, this run), one file, and
  this brief names no FIX round for this seat. The subject's own landed
  artefact `studies/git30-wave231-landing-1212.md` is readable in the clone
  and carries its row note with branch `burst/t_2612122219358f9217`
  (in-blob, `studies/git30-wave231-landing-1212.md:489-492`), so no
  brief-not-readable / BRIEF-MIRROR wait applies to this seat; the brief's
  BURST 404-mirror claimed-stuck rows (fill3g brief seats git1/git4/git21)
  are other rows, cited and not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration (provider/model written by this seat's environment
  before this row's first edit), never staged by this row — the same edit
  recorded in-tree by this seat's prior cuts
  (`studies/git30-wave231-landing-1212.md:29-33`).

Brief CHECK red first (2026-12-13T02:05:29Z, before this write):
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave247-landing-1212.md` exits 2 (no such file). The measured
count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Wave247 sweep, git clock for the 21 relayed seats (tier M, this run):
  commits 2026-12-13T01:40:27Z-01:41:56Z (89 s span), contiguous in the
  relayed subset, inside a 25-commit contiguous cluster
  01:40:22Z-01:42:01Z (99 s span, seeded by `d70e0c0` at 01:25:22Z); the
  subject's parent is `a00f75a` (git24), and 4 cluster commits carry no hub
  second in this brief (F8), so every hub statistic below is over the 21
  relayed seats, stated as such.
- Wave247 sweep, hub clock (tier B, this brief): hub done
  01:44:18Z-01:45:19Z (61 s span), twenty-one seats, git22 first at
  01:44:18Z and git30 last at 01:45:19Z; the subject is the 21st flip.
- Leader recount after the wave (tier B): probes 01:46:06Z and 01:48:55Z,
  OPEN=0 on each of the twenty-one seats, identical zero-set. Both probes
  postdate every relayed flip (probe 1 is 47 s after the last flip), so —
  unlike wave231's first probe — neither precedes its datum (F7).
- Clone HEAD freeze: `325df5331888150e7be391e2b932b7100c932c67`, committer
  2026-12-12T21:01:05-05:00 = 2026-12-13T02:01:05Z (git, tier M); every M
  cell below was read at that HEAD. Audit freeze 2026-12-13T02:05:29Z
  (`date -u`, this run, at this file's first write).
- My own row filed 2026-12-13T01:52:10Z (row-id decode, tier D) — 6m51s
  after the subject flip and 3m15s after the second probe, which is why
  this study exists.
- Everything below is true only at its stated freeze. The brief's other
  open-row context (READY still pending lander at last scan: remainder of
  READY46 not in this wave; scoped landed >=1074, cycle247; the fill's
  stated restore target open >=50 and every-seat >=1) is brief tier B at
  the 01:48:55Z probe, quoted and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble (`burst/KIT_PREAMBLE.txt:17`, this checkout) names
`tools/test_study_door.py` as this note's check; that path does not exist
here (`ls tools/` returns only `study_freshness_check.py`, this run), so
per in-tree precedent (`studies/git30-wave231-landing-1212.md:66-73`) the
note ships inside the deliverable. It is not claimed that the named door
test passes.

- **ASKS:** fill21 git30 allocation: audit this seat's own just-landed row
  `t_2612122219358f9217` (hub done 2026-12-13T01:45:19Z, SEEN+READY
  01:28:52Z) from hub row/note evidence to dated sources plus one ranked
  conclusion: its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated sources
  and a ranked fleet lesson (first = do first). One new file, this slug;
  nothing else changes. Stand down if the same file landed first from
  another row.
- **BEST:** Extend, do not rebuild. The subject's own landed artefact
  `studies/git30-wave231-landing-1212.md` (squash `755639a`, this sweep)
  already fixed this seat's tier labels, evidence-table, two-clocks and
  leg forms — and closed its subject chain at a measured READY->LANDED
  754 s from brief-stated seconds
  (`studies/git30-wave231-landing-1212.md:314-324`). What is new here and
  measurable nowhere earlier for this seat: the subject of this audit is
  that wave231 study row itself, landed **last** of 21 relayed seats with
  the **shortest** READY->LANDED of the wave (987 s, because it READY'd
  last), while filing age orders the drain at chance (105/210) — the
  cleanest possible split between queue-entry wait (11357 s before READY,
  92.0% of filed->LANDED) and landing treatment. No new tool; the cohort
  table below is this seat's existing house form, one wave wider.
- **DATA:** Measured this run at HEAD `325df53` (committer
  2026-12-13T02:01:05Z). Subject squash
  `755639af1160eced28e863fd9a897ca9ed1917e5` (committer
  2026-12-13T01:41:56Z), parent `a00f75a`, one file
  `studies/git30-wave231-landing-1212.md` +512/-0, blob
  `2355d6cf78a879a4a3f71a718eeb1eaa900b72f7` identical at the squash and at
  HEAD, ancestor of HEAD (exit 0), exactly one subject-naming commit for
  the subject row id — and one each for all 21 relayed row ids this run.
  The 21 relayed squashes sit in one 25-commit contiguous cluster; the 4
  unrelayed cluster commits are git6 `6429788`, git7 `42b4661`, git3
  `d382ce4`, git5 `92509ab` (M). Row-id decodes: first 12 digits as
  YYMMDDHHMMSS UTC (method `tests/test_fill23_claim_to_land_1210.py`,
  decode validated 2026-12-10). Hub seconds come from this brief only —
  the board is hub-side, the one local board path is gitignored
  (`.gitignore:7-8`), and in-tree `notes_of` drops note `at`
  (`burst/supervisor.py:102-105`, still true at HEAD) — so every hub
  second is tier B, never re-measured here.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the
  subject's identity five ways — done in DATA; (3) build the 21-row
  relayed cohort table (git order, hub seconds, filed decodes) from one
  measured script, with the 4 unrelayed cluster commits named, not filled
  in; (4) grade the subject's chain per leg with a tier per cell;
  (5) compute the legs and cohort statistics (READY-order concordance,
  filing-age concordance, spans, lag identity, READY->LANDED
  distribution) with stdlib `datetime` on labelled inputs; (6) findings
  F1-F8, ranked conclusion re-checking the wave231 winners, sources, then
  CHECK + freshness + full suite; (7) reader + checker sub-agents for the
  read-back and the run, per this row's working rules.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave247-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain
  tabulated with a tier per cell, LANDED second 01:45:19Z (B) with the
  landing squash identified five ways (M); READY->LANDED stated as the
  measured 987 s (B,B) with its 784 s READY->commit term; cohort table 21
  relayed rows plus 4 named NIC cluster commits, with both spans and the
  lag identity; >=5 dated sources inside thresholds (freshness exit 0);
  ranked conclusion winner first; every commit this row made touches this
  one studies file only, and `git status --porcelain` then shows nothing
  but the pre-existing unstaged harness `opencode.json` edit; full suite
  green with its count on the READY note.

## Question

The subject row is this seat's own fill11 row — the wave231 study itself —
SEEN+READY at 2026-12-13T01:28:52Z (brief) and flipped done at
2026-12-13T01:45:19Z (brief) as the 21st and last relayed flip of a sweep
whose relayed git clock ran 01:40:27Z-01:41:56Z and whose hub clock ran
01:44:18Z-01:45:19Z. What is its true note chain, what is its honest
READY->LANDED, was it first-try, and what does a last-place landing with
the wave's shortest READY->LANDED say about ordering a landing pass and
about quoting a row's wait?

Answer, up front: the landing is on main and verified five ways (F1); the
chain is complete on the hub seconds the brief states — filed
2026-12-12T22:19:35Z, SEEN+READY 01:28:52Z, squash 01:41:56Z, LANDED
01:45:19Z — with only the claim/pulse split and the SEEN's own second
inside the combined note unpinned (F2); **READY->LANDED is a measured
987 s (16m27s), the minimum of the 21 relayed values**, and 784 s of it is
READY->squash queue wait against a 203 s sweep, so quoting commit->note as
the latency understates this row's wait 4.9x (F3); the row is
**first-try** on the git evidence — one subject-naming commit, one file,
no FIX leg named for this seat (F4); **the pass is READY-FIFO, 209 pairs
concordant, 0 discordant, 1 tied READY second, while filing age is exactly
chance at 105/210** — the subject filed 2nd-oldest of 21 and landed last,
because its position was set by its READY second, not its filing (F5); and
the subject's filed->LANDED total of 12344 s is the 2nd-longest of the 21
but 11357 s of it (92.0%) accrued before READY, so any wait ranking that
pools filed->LANDED ranks this row near-slowest for a wait that is
actually the wave's shortest landing leg (F6). The refill leg is 411 s
after the flip and both probes already read OPEN=0, so filing the next row
from the LANDED event — not the probe pair — is this wave's first lesson
(F5, ranked conclusion).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured: commit objects read this run at
HEAD `325df53`, clone freeze 2026-12-13T02:01:05Z), **B** (brief-relayed:
this row's fill21 brief; the hub board is not in this clone), **D**
(derived: row-id first 12 digits as YYMMDDHHMMSS UTC, method
`tests/test_fill23_claim_to_land_1210.py`, or stdlib `datetime` subtraction
on labelled inputs), **B-text** (quoted by a file inside this clone) or
**NIC** (searched for, not found; never interpolated). Two clocks are kept
apart throughout: `commit_at` (committer UTC, M) and `note_at` (hub note,
B). Landing equivalence is tested five ways: subject-naming commit count,
`git show` stat, `merge-base --is-ancestor`, blob hash at the squash vs at
HEAD, and parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612122219358f9217` (id digits `261212221935`) | 2026-12-12T22:19:35Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py`) | Filing clock of the subject row; 2nd-oldest filing of the 21 relayed | Claim time or claimant |
| 2 | Claim / pulse flip to todo | second not stated in this brief for this seat | NIC (brief) / B absence | Nothing alone — the filed->READY leg below cannot be split into claim wait vs seat work | Whether the row sat in todo, was claimed, or waited on a mirror before SEEN |
| 3 | SEEN note | not separated from READY in this brief; the brief states one combined `SEEN+READY` second | B (combined) | A SEEN existed at or before 01:28:52Z | The SEEN's own second, or the pytest line it carried |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git30-wave231-landing-1212.md:66-136`) | B-text (in blob) | The landed attempt carried the FIRST-GO note the kit requires | That the kit's named door test ran — `tools/test_study_door.py` is absent in this checkout |
| 5 | READY note (at/by/sha) | **at 2026-12-13T01:28:52Z** (B, latest READY second of the 21); by the git30 seat; branch `burst/t_2612122219358f9217`, evidence sha deferred in-blob (`studies/git30-wave231-landing-1212.md:489-496`) | B (at) / B-text (document); the deferred evidence sha `cd9f08994ec80faf6ab1ffb16c4a3c64f867483a` is not an object in this clone (`cat-file` exit 128, M) | The row self-flagged READY with a named branch, 13m04s before its landed squash | The live branch head it named, or byte-equality against the dead branch |
| 6 | FIX round(s) after READY (K05) | none named in this brief for this row; no second subject-naming commit for the row id in the clone | B negative / M negative | No hold condition fired for this row at the audit freeze | A first-try PASS by itself — see F4 for the full evidence set |
| 7 | Landed squash naming seat git30 + row id | **`755639af1160eced28e863fd9a897ca9ed1917e5`**, exactly one subject-naming commit, committer 2026-12-13T01:41:56Z, parent `a00f75a` (git24, relayed position 20), relayed position 21 of 21 (full-cluster position 24 of 25), one file `studies/git30-wave231-landing-1212.md` +512/-0 | M | This sweep's landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `2355d6cf78a879a4a3f71a718eeb1eaa900b72f7` identical at `755639a:studies/git30-wave231-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | M | The study at HEAD is byte-for-byte the study that landed — PASS-ID, not PARTIAL-NOTE | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | Pre-land seat branch | branch `burst/t_2612122219358f9217` gone (no local or remote-tracking ref matches `*221935*`, this run) | M (absence) | The seat branch was pruned after the squash | The pre-squash tip commit — NIC |
| 10 | Hub LANDED flip | 2026-12-13T01:45:19Z — **21st and last relayed flip** of the sweep (git22 first 01:44:18Z) | B (brief) | Position on the hub clock; commit->note 203 s (D, F3) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing squash is `755639a` | NIC (note) / M (identified squash) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed` (exit 0), recorded in the landed file's own READY section (`studies/git30-wave231-landing-1212.md:498-509`) | B-text (in blob) | The row landed green; pre-land FIX rounds would have shown as a second commit or a hold — none exist | A count at an arbitrary later commit (later HEADs are re-measured on this row's READY note) |
| 13 | Leader OPEN=0 probes | 01:46:06Z (+47 s after the subject flip) and 01:48:55Z (+216 s), identical zero-set over the 21 seats | B | The seat was zeroed by this wave, hence this fill21 study exists; both probes postdate every relayed flip | The probes' scope beyond the 21 relayed seats, or any claim/READY second beyond row 5 |
| 14 | Audit freeze for this study | HEAD `325df53` committer 2026-12-13T02:01:05Z; audit freeze 2026-12-13T02:05:29Z | M | The state every M cell above was read at | Any hub-side state after 01:45:19Z |

Read strictly: rows 7-8 are the strongest facts (M). Row 5's READY second
is tier B, so 987 s is a **measured** span on two stated seconds, not a
replay — and both seconds are the brief's, which is exactly the datum the
standing rule asked to be exported at landing. Hub note text is NIC
throughout; nothing hub-side was re-measured in this clone.

## Legs — both clocks kept apart (derived on labelled inputs, computed this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1 -> 5) | 11357 s (3h09m17s) | D -> hub note (B) | D; unsplittable (row 2) — claim wait, brief read and seat work pooled; 2nd-longest of the 21 relayed legs |
| READY -> landed squash (5 -> 7) | **784 s (13m04s)** | hub note (B) -> committer (M) | D; pure lander-side queue + apply wait; the subject READY'd last of 21 and squashed last |
| landed squash -> LANDED note (7 -> 10) | **203 s (3m23s)** | committer (M) -> hub note (B) | D; the sweep leg for relayed position 21 of 21 — the wave minimum lag |
| **READY -> LANDED (total, 5 -> 10)** | **987 s (16m27s)** | hub note (B) -> hub note (B) | **measured** — the minimum of the 21 relayed values [987 s, 1124 s]; no interior NIC leg, because this brief states both seconds |
| filed -> LANDED note | 12344 s (3h25m44s) | D -> hub note (B) | D; a total, not a work time — 92.0% of it is the pre-READY leg; 2nd-longest filed->LANDED of the 21 |
| filed -> landed squash | 12141 s (3h22m21s) | D -> committer (M) | D |
| LANDED note -> leader probe 1 / probe 2 | 47 s / 216 s (probe gap 169 s) | hub note (B) -> hub probe (B) | D; both probes postdate the flip |
| LANDED note -> this row filed (refill leg) | 411 s (6m51s); 195 s after probe 2 | hub note (B) -> D | D; the refill still trails the probe pair (ranked rule 1) |
| landed squash -> clone HEAD committer (2026-12-13T02:01:05Z) | 1149 s (19m09s) | committer (M) -> committer (M) | M-derived; a mirror-lag ceiling only, not a point |

The **203 s is not READY->LANDED**. It is the sweep leg after the lander's
squash commit, decomposing under the pacing identity (F5) as 0 s
(relayed-git-end allocation: the subject squash *is* the relayed git end
at 01:41:56Z) + 203 s (relay end -> the subject hub note at 01:45:19Z).
The true READY->LANDED adds the 784 s the row spent READY before its
squash, which is 3.9x the sweep; quoting the sweep alone understates this
row's wait 4.9x. The subject's own wave231 cut named this exact pooling
trap (`studies/git30-wave231-landing-1212.md:222-231`); this cycle's brief
carries both seconds again, so the leg stays arithmetic, not a bound.

## Cohort — the wave247 sweep, 21 relayed seats in a 25-commit cluster (M; hub seconds B)

| Pos (git, relayed) | Seat | Row id | Fill | Landed artefact | Squash | Committer UTC | SEEN+READY (B) | Hub LANDED (B) | commit->note (D) | READY->commit (D) | READY->LANDED (D) | filed (D) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git22 | t_2612122146370a83b4 | fill10 | `studies/git22-wave228-landing-1212.md` | `2b88b83` | 01:40:27Z | 01:25:34Z | 01:44:18Z | 231 s | 893 s | 1124 s | 2026-12-12T21:46:37Z |
| 2 | git20 | t_261212235745d21a53 | fill4d | `studies/git20-wave238-landing-1212.md` | `fae0646` | 01:40:30Z | 01:26:09Z | 01:44:20Z | 230 s | 861 s | 1091 s | 2026-12-12T23:57:45Z |
| 3 | git9 | t_261213003930057640 | fill20 | `studies/git9-wave241-landing-1212.md` | `ba3552b` | 01:40:34Z | 01:26:09Z | 01:44:23Z | 229 s | 865 s | 1094 s | 2026-12-13T00:39:30Z |
| 4 | git13 | t_261212235743088fc9 | fill4d | `studies/git13-wave238-landing-1212.md` | `a1eed10` | 01:40:37Z | 01:26:15Z | 01:44:27Z | 230 s | 862 s | 1092 s | 2026-12-12T23:57:43Z |
| 5 | git19 | t_26121300111838e186 | fill5e | `studies/git19-wave239-landing-1212.md` | `5622eac` | 01:40:41Z | 01:26:20Z | 01:44:30Z | 229 s | 861 s | 1090 s | 2026-12-13T00:11:18Z |
| 6 | git16 | t_261213001116192723 | fill5e | `studies/git16-wave239-landing-1212.md` | `761ab40` | 01:40:45Z | 01:26:42Z | 01:44:33Z | 228 s | 843 s | 1071 s | 2026-12-13T00:11:16Z |
| 7 | git10 | t_26121300393228bbc6 | fill20 | `studies/git10-wave241-landing-1212.md` | `a993d77` | 01:40:50Z | 01:26:56Z | 01:44:37Z | 227 s | 834 s | 1061 s | 2026-12-13T00:39:32Z |
| 8 | git42 | t_261213004956b676e5 | fill2e | `studies/git42-wave242-landing-1212.md` | `dc35370` | 01:40:53Z | 01:27:10Z | 01:44:39Z | 226 s | 823 s | 1049 s | 2026-12-13T00:49:56Z |
| 9 | git35 | t_261213003943df16f5 | fill20 | `studies/git35-wave241-landing-1212.md` | `7dc4fb2` | 01:40:58Z | 01:27:22Z | 01:44:41Z | 223 s | 816 s | 1039 s | 2026-12-13T00:39:43Z |
| 10 | git11 | t_2612122357424be8e4 | fill4d | `studies/git11-wave238-landing-1212.md` | `b57f3b3` | 01:41:02Z | 01:27:24Z | 01:44:44Z | 222 s | 818 s | 1040 s | 2026-12-12T23:57:42Z |
| 11 | git8 | t_2612130039291396cb | fill20 | `studies/git8-wave241-landing-1212.md` | `6010161` | 01:41:06Z | 01:27:25Z | 01:44:47Z | 221 s | 821 s | 1042 s | 2026-12-13T00:39:29Z |
| 12 | git14 | t_261213001115682ef7 | fill5e | `studies/git14-wave239-landing-1212.md` | `6cb6a9e` | 01:41:10Z | 01:27:41Z | 01:44:50Z | 220 s | 809 s | 1029 s | 2026-12-13T00:11:15Z |
| 13 | git33 | t_261213003940f65e71 | fill20 | `studies/git33-wave241-landing-1212.md` | `357ccf0` | 01:41:12Z | 01:27:46Z | 01:44:53Z | 221 s | 806 s | 1027 s | 2026-12-13T00:39:40Z |
| 14 | git49 | t_261213003955330de6 | fill20 | `studies/git49-wave241-landing-1212.md` | `809ec0e` | 01:41:18Z | 01:27:56Z | 01:44:58Z | 220 s | 802 s | 1022 s | 2026-12-13T00:39:55Z |
| 15 | git15 | t_261213004955492a39 | fill2e | `studies/git15-wave242-landing-1212.md` | `18dd16a` | 01:41:24Z | 01:28:04Z | 01:45:02Z | 218 s | 800 s | 1018 s | 2026-12-13T00:49:55Z |
| 16 | git23 | t_2612130039351fe81a | fill20 | `studies/git23-wave241-landing-1212.md` | `9659ca4` | 01:41:29Z | 01:28:11Z | 01:45:04Z | 215 s | 798 s | 1013 s | 2026-12-13T00:39:35Z |
| 17 | git26 | t_2612122233167236fb | fill5d | `studies/git26-wave232-landing-1212.md` | `d2cbc61` | 01:41:39Z | 01:28:15Z | 01:45:08Z | 209 s | 804 s | 1013 s | 2026-12-12T22:33:16Z |
| 18 | git17 | t_261213003934b476a8 | fill20 | `studies/git17-wave241-landing-1212.md` | `2fe50d1` | 01:41:45Z | 01:28:33Z | 01:45:11Z | 206 s | 792 s | 998 s | 2026-12-13T00:39:34Z |
| 19 | git12 | t_26121300111375914d | fill5e | `studies/git12-wave239-landing-1212.md` | `c9e44af` | 01:41:48Z | 01:28:45Z | 01:45:14Z | 206 s | 783 s | 989 s | 2026-12-13T00:11:13Z |
| 20 | git24 | t_261212223314d00357 | fill5d | `studies/git24-wave232-landing-1212.md` | `a00f75a` | 01:41:52Z | 01:28:47Z | 01:45:16Z | 204 s | 785 s | 989 s | 2026-12-12T22:33:14Z |
| 21 | **git30** | **t_2612122219358f9217** | fill11 | `studies/git30-wave231-landing-1212.md` | **`755639a`** | **01:41:56Z** | **01:28:52Z** | **01:45:19Z** | **203 s** | **784 s** | **987 s** | 2026-12-12T22:19:35Z |

Readings (git-measured order; hub and READY seconds brief):

1. **Git order and hub order agree 21/21** on the relayed cells; each row id
   joins by exactly one subject-naming commit (measured for all 21, this
   run), so ordering rests on the object graph and the row-id join, never
   on clock proximity. The subject is last on both clocks.
2. **The pass is READY-FIFO: 209 pairs concordant, 0 discordant, 1 tied**
   between the 21 SEEN+READY seconds and commit order (computed this run;
   the tie is git20/git9, both relayed 01:26:09Z, ordered by squash).
   Under the same pairs, **filing age is exactly chance: 105/210
   concordant** against both commit and hub order. The subject is the
   drain's extreme witness: filed 2nd-oldest (2026-12-12T22:19:35Z, only
   git22 older at 21:46:37Z) yet READY'd last (01:28:52Z, 7 s after git12)
   and landed last — its position was set entirely by its READY second.
3. **The lag band falls 231 s -> 203 s, and the pacing identity explains
   it.** Relayed git span 89 s (01:40:27Z-01:41:56Z, 4.45 s/step), hub
   span 61 s (01:44:18Z-01:45:19Z, 3.05 s/flip), pause from relayed git end
   to first hub flip 142 s. With relayed git end 01:41:56Z,
   lag_i = (relay_end - commit_i) + (hub_i - relay_end): position 1 =
   89 s + 142 s = 231 s; the subject (position 21) = 0 s + 203 s. The git
   span exceeds the hub span, so later positions net LESS — the opposite
   sign to wave212 and the same sign as wave231, decided each drain by
   which span is larger, never carried across drains.
4. **The drain is not fill-aligned.** Twenty-one relayed commits carry
   seven fills (fill20 x8, fill5e x4, fill4d x3, fill2e x2, fill5d x2,
   fill10 x1, fill11 x1) across twenty-one seats; "wave247" names the
   refill this sweep produced, not the drain's membership. The subject's
   filed->READY leg (11357 s) is the drain's 2nd-longest relayed leg
   (only git22's 13137 s is longer); that is a delivery/queue-entry wait
   ahead of SEEN, not slow landing work.
5. **The full git cluster is 25 commits; 21 are relayed.** Between and
   around the relayed rows sit git6 (`6429788`, 01:40:22Z, cluster position
   1), git7 (`42b4661`, 01:41:15Z, position 15), git3 (`d382ce4`,
   01:41:33Z, position 19) and git5 (`92509ab`, 01:42:01Z, position 25),
   each one file, each a `studies/*-landing-1212.md` payload. This brief
   relays no hub second for them and its probes name only the 21 zeroed
   seats, so their hub legs are NIC and excluded from every hub series
   above — the consistent reading is that those seats still held another
   open row after this land (inference from the brief's framing, tier D),
   which is also why the fill filed 21 studies rather than 25. The subject
   is full-cluster position 24 of 25, relayed position 21 of 21.

## Findings

F1. **The subject landing is on main: identity verified five ways.**
Exactly one commit subject names `t_2612122219358f9217` in the clone (this
run, HEAD `325df53`); `git show` gives one file,
`studies/git30-wave231-landing-1212.md` +512/-0, parent `a00f75a`;
`merge-base --is-ancestor 755639a HEAD` exits 0; blob
`2355d6cf78a879a4a3f71a718eeb1eaa900b72f7` is identical at the landed
squash and at HEAD; the commit subject names seat git30 and the row id.
PASS-ID, not PARTIAL-NOTE — the same five-way form wave231 applied to
`f7e9a0f`.

F2. **The chain is complete on stated seconds except the claim split.**
Filed 2026-12-12T22:19:35Z (D); SEEN+READY 01:28:52Z (B, combined — the
latest READY second of the 21); landed squash 01:41:56Z (M); LANDED note
01:45:19Z (B). Two legs remain unpinned and are labelled, not
interpolated: the brief states no claim/pulse second for this seat
(row 2, NIC), so the 11357 s filed->READY leg cannot be split into queue
wait vs seat work; and the SEEN's own second is combined with READY. The
subject's READY-named branch is gone and its deferred evidence sha
`cd9f089…` resolves nowhere in this clone (M, row 5), so the READY's
document form is all the clone pins — again the same shape wave231
recorded.

F3. **READY->LANDED is a measured 987 s, and it is the wave minimum.**
784 s READY->squash + 203 s squash->LANDED note = 987 s, with no interior
NIC leg. Because the subject READY'd last (01:28:52Z) and landed last, it
waited least: across the 21 relayed pairs READY->LANDED runs
[987 s, 1124 s], mean 1041.8 s, median 1039 s, and the subject's 987 s is
the minimum — its queue term 784 s is the 2nd-smallest (only git12's
783 s is shorter) and its lag 203 s is the smallest, both consequences of
last position under a falling lag ladder (F5). Any latency budget built
on commit->note alone understates this row's wait by 4.9x, and understates
the first relayed row (git22: 893 s queue + 231 s sweep = 1124 s) by the
same shape.

F4. **First-try for the subject, evidenced — not asserted.** One
subject-naming commit for the row id (M); one file, no second commit for
the row id; no FIX exit named for git30 in this brief (B negative); the
landed file's own READY section records the suite green at landing
(`5093 passed, 4 skipped, 312 xfailed`, exit 0;
`studies/git30-wave231-landing-1212.md:498-509`). The same one-commit
count holds for all 21 relayed row ids and all 4 unrelayed cluster rows
(M, this run), so no row in the 25-commit cluster shows a second landing
commit at this freeze. A FIX that produced no new commit, or a retry
inside the builder branch, remains invisible — that is the ceiling of the
evidence, stated rather than rounded up.

F5. **The pass is READY-FIFO; filing age is the wrong key, and the lag
falls on cadence alone.** READY order vs commit order: 209 concordant,
0 discordant, 1 tied pair (git20/git9 share 01:26:09Z). Filing age:
105/210 against both clocks — exactly chance. The subject filed
2nd-oldest yet committed and flipped last; a lead reading drain order as
filing order would misplace this row by nineteen positions. The lag
ladder falls 231 s -> 203 s because the hub side runs faster (61 s over
20 flips = 3.05 s/step) than the git side (89 s over 20 squashes =
4.45 s/step) against a 142 s pause after the relayed git end — both
endpoints are identities (231 = 89 + 142; 203 = 0 + 203), so the direction
is the sign of (hub span - git span), never a per-row signal.

F6. **The filed wait dwarfs the landing wait — pool them and the ranking
inverts completely.** Filed->READY 11357 s is 92.0% of filed->LANDED
12344 s and the 2nd-longest pre-READY leg of the 21 (git22 longest at
13137 s). Ranked by filed->LANDED, git30 is the drain's 2nd-slowest
(12344 s vs git22's 14261 s); ranked by READY->LANDED it is the fastest
(987 s, F3). The pre-READY leg pools claim wait, brief delivery and seat
work into one unsplittable number (F2 row 2) — it measures when the row
entered the queue, not how the landing pass treated it. Any seat or row
lag ranking must split at READY, as the leg taxonomy in
`tests/test_fill23_claim_to_land_1210.py` already requires. Wave231's
subject was middle on both rankings; this subject is the extreme case
(second-oldest filed, shortest landing) that makes the split undeniable.

F7. **Two OPEN=0 probes, both after the wave — and the refill still trails
them.** Probe 1 at 01:46:06Z is 47 s after the subject flip (the last
relayed flip) and probe 2 at 01:48:55Z is 216 s after it (gap 169 s), so
both probes are consistent with observing all 21 relayed flips — this
wave has no wave231-style pre-flip probe anomaly. Yet this fill21 row was
filed at 01:52:10Z (D): 411 s after the subject flip, 364 s after probe 1
and 195 s after probe 2, by which time both probes already read OPEN=0.
The leader sees each flip event (it posts the LANDED note); the refill
does not use it. `burst/supervisor.py`'s last touch is still
2026-12-12T18:03:39Z (M, `d5cdeba`) and `notes_of` still drops note `at`
(lines 102-105 at HEAD), so the probe-keyed refill named a wave ago
remains unadopted in code.

F8. **Other open rows at freeze, cited honestly.** The four unrelayed
cluster commits (git6, git7, git3, git5 — cohort reading 5) have NIC hub
seconds in this brief; the BURST rows still claimed on 404-mirror with
fill3g briefs (git1/git4/git21 seats, awaiting BRIEF-MIRROR or a leader
slice), the remainder of READY46 still pending the lander at last scan,
scoped landed >=1074 (cycle247) and the fill's stated open >=50 /
every-seat >=1 restore target are brief tier B at the 01:48:55Z probe and
are not re-measured here. All 25 cluster payloads are
`studies/*-landing-1212.md` (M); under C14 none of them counts as gain —
a study is evidence, and "scoped landed >=1074" is a land-rate meter, not
a ship that beat live on unseen weeks. This row's own brief is readable,
so no BRIEF-MIRROR wait applies to this seat.

## Ranked conclusion (first = do first)

Prior winners re-checked at this freeze (M): wave231 rule 1 (export the
READY and LANDED seconds per row in code) — **adopted in the brief,
unadopted in code**: this brief relays both seconds for all 21 seats,
which is what made F3-F6 arithmetic, but `notes_of` still drops `at`
(`burst/supervisor.py:102-105`) and `RowResult` still carries no
timestamp (`superleader/landing_process.py:347-366`), both read at HEAD
this run; wave231 rule 2 (order by READY, publish position + spans) —
**confirmed again** at 209/0/1-tie with a falling 231 s -> 203 s ladder
explained by the spans (F5); wave231 rule 3 (budget from the queue term)
— **confirmed**: queue [783 s, 893 s] against sweep [203 s, 231 s];
wave231 rule 4 (split rankings at READY) — **confirmed at the extreme**
(F6); wave231 rule 5 (verify five ways) — **done again** (F1), with the
builder sha still a dead pointer (F2 row 5).

1. **File each zeroed seat's next row from the LANDED flip event, not the
   probe pair.** This seat: flip 01:45:19Z, probes already OPEN=0 at
   +47 s and +216 s, refill filed +411 s (195 s after probe 2) (F7). The
   supervisor already posts the LANDED note on that event; keying the
   refill to it recovers ~411 s x 21 seats this wave at zero new tool and
   zero new data. This is H01 applied to the refill leg: a landed row
   frees its seat at the flip, not at the census.
2. **Export the READY second (and the LANDED second) per row in code, not
   only in the leader's brief.** Keep `at` in `notes_of`
   (`burst/supervisor.py:102-105`) and carry ready/landed timestamps on
   `RowResult` (`superleader/landing_process.py:347-366`, fields at
   347-366 this run) with a test asserting the fields are emitted per row
   (red first, then green). Adopted in the brief this wave — every leg
   above became arithmetic — but a drain whose brief omits a second is
   still a bound, and the READY second is still only combined with SEEN.
3. **Order and read a drain by the READY note, never by filing age, and
   publish position plus both spans beside any lag.** This drain:
   READY-FIFO 209/0/1-tie, filing age 105/210 (chance), lag falling
   231 s -> 203 s = pause 142 s + (git span 89 s vs hub span 61 s). With
   rule 2 both readings are readouts; without it the queue key has to be
   reconstructed from a brief, which is what this study did.
4. **Split every wait ranking at READY.** Filed->LANDED pools queue entry
   with landing treatment: this row ranks 2nd-longest by filed->LANDED
   (12344 s) and shortest by READY->LANDED (987 s). Report filed->READY
   and READY->LANDED as separate legs (the taxonomy already in
   `tests/test_fill23_claim_to_land_1210.py`), or the ranking punishes
   seats for delivery wait they did not cause.
5. **Verify the landed sha five ways before any chain cell is written,
   and record only resolvable shas.** Done here for `755639a` (F1). The
   READY-named builder sha `cd9f089…` resolves nowhere in this clone (M)
   and the seat branch is gone, so first-try rests on the one-commit
   count plus the in-blob suite line (F4); the landed squash sha in the
   LANDED note is the resolvable anchor.

**Winner: rule 1, executed first** — file the next row from the LANDED
flip event the supervisor already posts. It is the only lesson that
returns measured minutes on the very next wave with no new schema: this
seat sat zero for 411 s behind a probe pair that already knew. Rule 2
makes the readiness legs mechanical in code (the brief proved the payoff
twice now); rules 3-5 keep the reading and the reporting honest.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill21 brief `t_261213015210923074` (git30 allocation: subject row `t_2612122219358f9217` done 2026-12-13T01:45:19Z, SEEN+READY 01:28:52Z; burst_lander sweep window 01:44:18Z-01:45:19Z over the 21 seats with each seat's own done second and SEEN+READY second; leader probes 01:46:06Z and 01:48:55Z OPEN=0 each, identical zero-set; BURST 404-mirror claimed rows with fill3g briefs; remainder of READY46 pending at last scan; scoped landed >=1074, cycle247; restore target open >=50 / every-seat >=1) | 2026-12-13 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `325df53` (committer 2026-12-13T02:01:05Z), audit freeze 2026-12-13T02:05:29Z: five-way identity of `755639a`, blob equality `2355d6cf`, parent `a00f75a`, the 25-commit contiguous cluster table (21 relayed + git6/git7/git3/git5 named NIC), one subject-naming commit per relayed row id (21/21), seat-branch absence, builder sha `cd9f089…` not an object (exit 128), row-id decodes, `git log --all -- studies/git30-wave247-landing-1212.md` = 0 lines, `ls studies \| grep -c wave247` = 0, UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed file `studies/git30-wave231-landing-1212.md` (squash `755639a`, committer 2026-12-13T01:41:56Z, +512/-0): 5-part FIRST-GO note (lines 66-136), evidence table (lines 185-200), legs and pooling trap (lines 210-231), ranked conclusion (lines 373-419), READY section (lines 489-512) with in-blob branch `burst/t_2612122219358f9217`, deferred evidence sha and the in-blob suite line | 2026-12-13 | tool (within 60d) |
| S4 | Subject's subject file `studies/git30-wave212-landing-1212.md` (this seat's wave212 cut, as cited inside S3): the [154 s, 4119 s] bound form and the READY-export rule this study re-checks | 2026-12-12 | tool (within 60d) |
| S5 | Sister payloads landed in the same 25-commit cluster (M, this run): `studies/git7-wave241-landing-1212.md` (`42b4661`, 2026-12-13T01:41:15Z) and the twenty other relayed payloads listed in the cohort table with their squash shas/stamps, plus the four unrelayed cluster payloads git6/git7/git3/git5 | 2026-12-13 | tool (within 60d) |
| S6 | `tests/test_fill23_claim_to_land_1210.py` (read at HEAD this run): the row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method (validated 2026-12-10) and the claim->READY->commit->LANDED leg taxonomy this study's legs follow | 2026-12-12 | method (within 2y) |
| S7 | `burst/supervisor.py:102-105` and `.gitignore:7-8` (read at HEAD this run; supervisor last touch 2026-12-12 via `d5cdeba`): `notes_of` drops note `at`, and the local board path is gitignored, so hub note seconds are tier B via the brief and never re-measured in this clone | 2026-12-13 | tool (within 60d) |
| S8 | `superleader/landing_process.py:347-366, 973` and `superleader/ready_note.py:48-65` (read at HEAD `325df53` this run): the landing pass whose `RowResult` carries row/branch/sha but no timestamp, which rule 2 extends; the READY grammar `READY <branch> <sha12>` the subject's deferred sha follows | 2026-12-13 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py` (read at HEAD this run): the 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-13 | tool (within 60d) |
| S10 | This worktree's pre-existing unstaged `opencode.json` harness edit (provider/model seat configuration, observed at claim time): never staged by this row, per this seat's standing CHECK note | 2026-12-13 | tool (within 60d) |

Ten dated sources; tool sources S1-S5, S7-S10 are within 60 days of
2026-12-13, method source S6 within 2 years. Hub note seconds
(SEEN+READY, LANDED, probes) are brief tier B (S1); the claim/pulse
second for this seat and the hub seconds of the four unrelayed cluster
commits are NIC in this brief and are never interpolated. Nothing
hub-side was re-measured in this clone and no number above rests on an
invented timestamp.

## Risks

- Every hub second in this study is brief tier B; the 987 s is arithmetic
  on two stated seconds, not a replay. If a hub export disagrees with the
  01:45:19Z flip or the 01:28:52Z READY, F3 and rule 2 must be re-issued,
  not patched.
- The subject SEEN second is combined with READY and the claim/pulse
  second is NIC, so the 11357 s filed->READY leg is a pooled interval,
  not a measured work time (F2, F6).
- n=21 relayed pairs inside a 25-commit cluster. The READY-FIFO reading
  (209/0/1-tie) rests on 21 READY seconds from one brief; the cohort
  medians are over the same 21. All are reported as such, and the four
  unrelayed commits are excluded from every hub series, never imputed.
- The band direction rests on the pacing identity, which is arithmetic
  under order-preserving clocks; it is not a replay of the lander's
  internals, and the queue term is measured from stated seconds, not read
  from the lander's queue file (that file is hub-side and absent here).
  The identity is stated over the 21 relayed seats; the full-cluster
  pause differs because git6/git5 bound the cluster, not the relay.
- Other-open-row states (BURST 404-mirror claims, READY46 remainder,
  scoped landed >=1074, open >=50 target) are brief tier B at the
  01:48:55Z probe; the git-visible cluster is the only later work this
  audit read.
- First-try is a bounded negative (F4): a FIX with no new commit is
  invisible to git. The builder sha quoted in the landed blob resolves
  nowhere in this clone, so branch==squash stays unverifiable.

## FILES

studies/git30-wave247-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave247-landing-1212.md`
  — red first (exit 2, no file, measured 2026-12-13T02:05:29Z), green
  count carried on the READY note below (floor >= 5); the count is
  re-measured after every restatement of that note, since the note itself
  carries dated lines.
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave247-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Full suite: `python3 -m pytest -q` — last line carried on the READY
  note. This row adds no code; the count is measured on the committed
  state by the checker sub-agent and reported on the READY note.
- `git status --porcelain` — shows only the pre-existing unstaged harness
  `opencode.json` edit, which is not this row's; every commit this row
  made touches this one studies file only (`git show --stat`, per commit).

## READY

READY: branch `burst/t_261213015210923074`; evidence commit: the first
commit that adds this file — its sha is recorded on the line below after
the commit, and on the row note (the supervisor pushes). One new file:
`studies/git30-wave247-landing-1212.md`.

- Evidence commit:
  `77842f67adced74740f1a8a5fb2b569f8db588fc` (first commit adding this
  file; the final commit re-states this READY line only)

CHECK output (measured 2026-12-13, re-run after this restatement): brief
CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave247-landing-1212.md` = 61 (exit 0, floor >= 5,
re-measured after this restatement); freshness
`python3 tools/study_freshness_check.py
studies/git30-wave247-landing-1212.md` = exit 0, `dated=18
oldest=2026-12-10 reference=2026-12-13`; full suite
`python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed
in 170.93s (0:02:50)` (exit 0, checker sub-agent run on the committed
state at evidence commit `77842f6`). `git status --porcelain` then shows
only the pre-existing unstaged harness `opencode.json` edit, never staged
by this row; every commit this row made touches this one studies file
only.
