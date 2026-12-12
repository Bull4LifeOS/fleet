# git30 wave27 landing audit: the LANDED sha is real, blob-stable, and direct — READY→LANDED still uncomputable

Slug: `git30-wave27-landing-1212` · Date: 2026-12-12 · Seat: git30 · Row: t_261212015036d91763
Spawning row (this study): `t_261212023511392934` · LANDED sha `9f942557cc4fd395bc6718fa36269a131457ba82` (hub note 2026-12-12T02:28:36Z, brief-supplied)

Freshness thresholds applied this run: tool/model/API sources must be ≤60 days and
method sources ≤2 calendar years from the study date above; proven math is cited
in bare years and is not counted as a dated source (`tools/study_freshness_check.py`).

## STUDY note (5 parts, FIRST-GO, written before the first content edit on this row)

- ASKS: One new file `studies/git30-wave27-landing-1212.md` auditing
  this seat's landed row `t_261212015036d91763`: full note chain
  (claim/SEEN → READY at/by/sha → LANDED note sha/at), READY→LANDED latency,
  first-try or FIX-rounds, then ≥5 dated sources and a ranked fleet lesson
  (first = do first). Verify squash equivalence of the LANDED sha myself;
  do not assume it. Stand-down first if the same file landed from another row.
- BEST: Reuse the measured-cohort form of the sibling wave studies: read the
  landing commit and its first-parent chain in this clone with `git show` /
  `git log --first-parent`, keep committer time, hub LANDED note time, and
  the row-id-derived clock in separate columns, and mark every hub figure
  brief-supplied (B) where the clone holds no board DB. The landed carrier
  for this row, `studies/git30-wave18nonfill-landing-1212.md`, is read as
  the landed study text itself (242 lines), not re-derived.
- DATA: Measured in this clone 2026-12-12: `git show` for `9f942557cc4f`
  (subject, committer time, parent, single added file), blob equality of
  that file at the landed commit, at `main`, and at HEAD, path-existence
  and blob-stability for all 20 allocated cohort paths, the 25-commit
  first-parent block for the whole wave, and stand-down checks (target slug
  absent: glob and `git log --all` for the slug both empty, 2026-12-12;
  grep for the row id hits only its own landed study, lines 3, 158, 241).
  Brief-supplied (B): hub LANDED instants 2026-12-12T02:27:41Z–02:28:38Z
  and the 02:34:33Z leader probe (OPEN=0 per seat). No board DB in clone:
  no SEEN/BURST/mirror/READY timestamps for this row exist in-tree, so
  READY→LANDED latency is reported as not computable, never proxied
  silently. Freeze times: hub wave window 2026-12-12T02:27:41Z–02:28:38Z (B),
  committer window 2026-12-12T02:24:12Z–02:25:20Z (measured), leader probe
  2026-12-12T02:34:33Z (B), measurement HEAD `a6c08562fa2b` committer
  2026-12-12T02:53:28Z (measured).
- PLAN: (1) stand-down slug check; (2) verify the LANDED sha on main —
  ancestor, parent, files, blob at HEAD vs at landing; (3) rebuild the
  20-row allocated cohort plus the 5 interspersed commits (25 total) in
  both clocks and compare order, lags, and delivery paths; (4) tabulate
  this row's chain with unknowns stated; (5) rank the fleet lesson.
  DONE-10/10 decides.
- DONE-10/10: only `studies/git30-wave27-landing-1212.md` added
  (`git status` clean otherwise, harness config edit restored);
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` ≥5 on this file;
  ≥5 dated Sources inside threshold (freshness checker exit 0);
  evidence tables carry row ids, shas, and timestamps with freezes stated;
  ranked conclusion with rule 1 = do first; full suite
  `python3 -m pytest -q` green, pass count on the RESULT line;
  READY note (branch/sha + CHECK output) on the row.

## Question

For git30's landed row `t_261212015036d91763` (LANDED `9f942557cc4f`,
hub note 2026-12-12T02:28:36Z B): what does the in-clone evidence actually
prove — note chain, READY→LANDED latency, first-try status, and squash
equivalence — and what is the one fleet check that would have caught this
wave's delivery anomaly before the row flipped?

## Evidence

### E1 — This row's chain: what is measured, what is brief-supplied, what is absent

| Step | Value | Source / clock |
|---|---|---|
| Row id | `t_261212015036d91763` | brief allocation 2026-12-12 (B); landed study header (`studies/git30-wave18nonfill-landing-1212.md:3`) |
| Row-id-derived instant | 2026-12-12T01:50:36Z | derived from the id digits (`261212`+`015036`), labelled derived — **not** a SEEN/READY note timestamp |
| SEEN / BURST / mirror notes | not in clone | repo grep for the row id: 3 hits, all in its own landed study (lines 3, 158, 241); no board DB in clone |
| READY at/by | not in clone | landed study records no READY instant (its READY line is self-declared form, line 241); hub READY→LANDED latency therefore **not computable (n=0 publishable)** |
| Landing commit | `9f942557cc4fd395bc6718fa36269a131457ba82` | measured `git show` 2026-12-12: subject `SL-GOAL study git30-wave18nonfill-landing-1212 [fill21] (burst agent git30, row t_261212015036d91763)` |
| Committer time | 2026-12-12T02:25:18Z | measured (`2026-12-11T21:25:18-05:00`); git-push clock, kept separate |
| Parent | `4f01c64c7771` (git1's double-landing study) | measured `git show`; linear first-parent chain, no merge commit |
| Files in landing commit | `A studies/git30-wave18nonfill-landing-1212.md` only (+242) | measured `git show --name-status`; **direct** studies delivery — unlike this seat's previous wave, whose allocated path never entered git history (E2 note) |
| Hub LANDED note | 2026-12-12T02:28:36Z, position 19 of 20 allocated (24 of 25 committer-ordered) | brief-supplied (B); committer→hub lag **198s** recomputed this run |
| Squash equivalence | verified, not assumed | commit is an ancestor of `main` and of HEAD; carrier blob at landing `29976531bd8c4831d157b3edc3aee26e61fe3ba0` == blob at `main` == blob at HEAD (measured 2026-12-12) |
| Proxy clocks (derived, not READY latency) | row-id→committer 2082s; row-id→hub LANDED 2280s | recomputed 2026-12-12 from the derived instant above; never quoted as READY→LANDED |
| First-try? | no in-repo FIX commit; hub state unknown | `git log --all -- studies/git30-wave18nonfill-landing-1212.md` = exactly 1 commit (`9f942557`); `git log --all --grep=t_261212015036d91763` = exactly 1. The brief names git5's READY as the round-2 FIX recovery among the still-READY rows (B), not git30 — but a hub FIX note for this row, if any, is not in this clone, so "first-try on the hub axis" is **unproven**, stated plainly |

The delivery-form contrast with the previous wave is measured, not
assumed: this row landed `studies/git30-wave18nonfill-landing-1212.md`
directly (1 file, E1), the same direct form as all 19 other allocated
rows in this wave (E2 census). The previous wave's git30 row landed a
carrier-only test whose allocated studies path has 0 occurrences in all
history (audited in the landed study above, E1 row "Allocated studies
path" in its predecessor form). The anomaly class is therefore closed
for this seat on this row — and still worth a lander-side path check,
because the check, not the seat's habit, is what changed.

### E2 — The 20 allocated rows (plus 5 interspersed) in both clocks

Brief (B): the burst_lander landed 25 rows in 57s, hub window
2026-12-12T02:27:41Z–02:28:38Z. In this clone the committer block is
25 first-parent commits, 2026-12-12T02:24:12Z–02:25:20Z (68s): the 20
allocated rows below plus 5 interspersed commits — git4 `608e5b4c`
(SL-PLAN round 28 C/D), git3 `b3ef1551` (SL-PLAN A/B), git6 `cc0443d4`
(SL-PLAN G/H), git5 `924eab81` (SL-PLAN E/F), git1 `4f01c64c` (git1
double-landing study). All 20 allocated LANDED shas exist on `main`;
first-parent order of the allocated subset is identical to hub LANDED
order (20/20 concordant, recomputed 2026-12-12). Lag (hub − committer,
allocated subset): min 198s, max 217s, median 212s, mean 210.6s.

| Pos (hub) | Seat | LANDED sha | Hub LANDED 2026-12-12 (B) | Committer UTC (measured) | Lag | Landed path |
|---|---|---|---|---|---|---|
| 1 | git13 | `dc13aadde8de` | 02:27:41Z | 02:24:12Z | 209s | studies/git13-h19-landing-1212.md |
| 2 | git21 | `1c5f831e2c20` | 02:27:44Z | 02:24:14Z | 210s | studies/git21-helpr-landing-1212.md |
| 3 | git19 | `0898239b9f52` | 02:27:46Z | 02:24:17Z | 209s | studies/fill19-fill27-landed-rate-1212.md |
| 4 | git28 | `c3cace14ccc5` | 02:27:49Z | 02:24:19Z | 210s | studies/git28-tworow-landing-1212.md |
| 5 | git12 | `3f45433cf0ca` | 02:27:53Z | 02:24:23Z | 210s | studies/git12-zero-recovery-landing-1212.md |
| 6 | git39 | `4362bdd451d5` | 02:27:55Z | 02:24:25Z | 210s | studies/git39-40minwait-landing-1212.md |
| 7 | git40 | `1d7f6fb0cbbc` | 02:28:01Z | 02:24:29Z | 212s | studies/pulse-chain-landed-1212.md |
| 8 | git31 | `af5f17af8e88` | 02:28:03Z | 02:24:31Z | 212s | studies/git31-seen-wave18-landing-1212.md |
| 9 | git10 | `ab4dcafa13d5` | 02:28:06Z | 02:24:33Z | 213s | studies/git10-planr27-landing-1212.md |
| 10 | git24 | `6a799f78f902` | 02:28:10Z | 02:24:37Z | 213s | studies/git24-fill12first-landing-1212.md |
| 11 | git26 | `0a3208707783` | 02:28:12Z | 02:24:38Z | 214s | studies/git26-r3journey-landing-1212.md |
| 12 | git9 | `ac98029e36c6` | 02:28:15Z | 02:24:40Z | 215s | studies/git9-first-flip-1212.md |
| 13 | git22 | `1868a780efce` | 02:28:17Z | 02:24:42Z | 215s | studies/git22-wave18other-landing-1212.md |
| 14 | git29 | `38f2a4e12634` | 02:28:19Z | 02:24:44Z | 215s | studies/git29-mirrorcohort-landing-1212.md |
| 15 | git25 | `96c8a31c918b` | 02:28:23Z | 02:24:46Z | 217s | studies/git25-fill12mid-landing-1212.md |
| 16 | git27 | `0bbcd8e60352` | 02:28:26Z | 02:24:49Z | 217s | studies/git27-fill12tail-landing-1212.md |
| 17 | git23 | `e3dd4d088167` | 02:28:28Z | 02:24:52Z | 216s | studies/git23-r3wave18-landing-1212.md |
| 18 | git8 | `41b12d78b3f4` | 02:28:30Z | 02:25:11Z | 199s | studies/git8-r27-landing-1212.md |
| 19 | **git30** | **`9f942557cc4f`** | **02:28:36Z** | **02:25:18Z** | **198s** | **studies/git30-wave18nonfill-landing-1212.md** |
| 20 | git2 | `e89b71a9dc28` | 02:28:38Z | 02:25:20Z | 198s | studies/git2-double-landing-1212.md |

Delivery census over the 20 allocated (measured 2026-12-12): direct
`studies/*.md` ×20, carrier-only ×0, non-study ×0. Every allocated path
exists at HEAD and every blob at HEAD equals its blob at landing
(20/20, measured this run) — the previous wave's carrier-only anomaly
for this seat does not recur in this wave. One timing anomaly, reported
without a trend claim: the git23→git8 committer gap is 19s (allocated
gaps otherwise 1–4s; the gap contains no interspersed commit — git5,
git1, git30, git2 follow git8 within 9s), so the lag drops 216s→199s
at position 18 and settles at 198s for positions 19–20 (git30 tied
minimum). The 57s hub span of the allocated 20 equals the brief's
"25 in 57s" hub span (B); the other five rows' hub instants are not in
this brief's allocation, so no hub lag is computed for them.

Other open rows at brief freeze (B, 02:34:33Z probe): 5 READY rows
awaiting verdicts (git1/git3/git4/git5/git6, READYs 02:11–02:14Z, git5
the round-2 FIX recovery), Fill24's 23 rows todo unclaimed, and
HELP-blocked rows separate from the seats above. Measured after that
freeze, at HEAD `a6c08562` (committer 2026-12-12T02:53:28Z): git1, git3,
git4 and git6 landed further commits at 02:39:20Z–02:39:33Z — recorded
here as post-freeze measurement, not folded into the wave-27 lags.

### E3 — READY→LANDED latency and first-try, stated at their true coverage

- READY→LANDED latency for `t_261212015036d91763`: **not computable**
  (0 publishable READY instants in clone; E1). The computable clocks are
  committer→hub = 198s (position 19, allocated range 198–217s) and the
  two derived row-id proxies (2082s / 2280s). Quoting any proxy as
  READY latency would manufacture a number the notes do not contain.
- First-try: in-repo evidence is a single landing commit, direct
  single-file delivery, no FIX commit under the row id or the path
  (E1). Hub-axis first-try (no FIX note ever posted) cannot be proven
  from this clone. Both halves are reported; neither is rounded up.

## Sources

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| S1 | This study's spawning brief (fill20, git30-wave27): allocation, cohort hub instants, freeze probe | 2026-12-12 | row `t_261212023511392934` brief (hub) | Question, E2 hub column (B), freezes |
| S2 | Landed commit for `t_261212015036d91763`, measured with `git show` | 2026-12-12 | `9f942557cc4fd395bc6718fa36269a131457ba82` (committer 2026-12-12T02:25:18Z) | E1 chain, parent, files, blob |
| S3 | Landed study delivered direct by that commit | 2026-12-12 | `studies/git30-wave18nonfill-landing-1212.md` (242 lines; commit `9f942557`) | Delivery-form contrast, READY form, row-id grep hits |
| S4 | Cohort landing block, first-parent on main, measured with `git log`/`git show` | 2026-12-12 | 25 shas in E2 text (committer window 2026-12-12T02:24:12Z–02:25:20Z) | E2 order concordance, lags, delivery census, interspersed 5 |
| S5 | Post-freeze landings at measurement HEAD | 2026-12-12 | `9b73fa4d` (git1, 02:39:20Z), `951422b1` (git3, 02:39:25Z), `80b5d251` (git6, 02:39:29Z), `f218ccf4` (git4, 02:39:33Z), HEAD `a6c08562` (02:53:28Z) | E2 post-freeze note only |
| S6 | Study freshness checker (dating thresholds applied here) | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py:4-8,30` | Thresholds, Check discipline |
| S7 | Landing-gate hardening commit (READY/LANDED note discipline) | 2026-12-09 | commit `2bc5454` (2026-12-09T13:25:52Z), `superleader/land_gate.py` | READY-note form (E1) |
| S8 | Predecessor wave-landing audit form (git37 wave25) | 2026-12-12 | commit `2c669cc` (2026-12-12T02:09:28Z), `studies/git37-wave25-landing-1212.md` | STUDY-note + evidence-table form reused |
| S9 | Evidence SHA discipline study | 2026-12-11 | commit `66d6aa5` (2026-12-11T02:12:05Z), `studies/evidence-sha-discipline-1210.md` | Three-sha / blob-equality verification form |

Nine dated sources, 2026-12-09 to 2026-12-12, inside the 60-day tool
class at the 2026-12-12 study date. Hub LANDED instants are brief-supplied
(B) in the tables, not in-tree sources; committer times, shas, paths, and
blob equality are measured in this clone on 2026-12-12.

## Findings: ranked fleet lesson (first = do first)

1. **Verify the deliverable at its allocated path and blob at flip time —
   do this first.** This row passes it (direct `studies/*.md`, blob
   `29976531bd8c` identical at landing, `main`, and HEAD; 20/20 cohort
   paths exist with stable blobs, E2), and the same seat failed it last
   wave (carrier-only, allocated path absent from all history). The
   difference between the two waves is the check, not the seat: one
   lander-side path-existence + blob-equality check at flip time
   certifies the right artifact in both waves and turns a per-seat audit
   into a flip-time fact.
2. **Publish the READY instant with the LANDED note, or latency stays
   uncomputable.** This row: READY→LANDED n=0 publishable (E3); only
   committer→hub (198s) and derived row-id proxies (2082s/2280s) exist,
   on different clocks. One `READY <at>` field in the lander note makes
   latency an evidence table instead of a reconstruction per seat.
3. **Keep the three clocks separate and report the lag distribution.**
   Committer window 68s (25 commits) vs hub window 57s (allocated 20,
   B); lag 198–217s, median 212s. The 19s git23→git8 committer gap is
   the wave's one timing anomaly — note it, do not fit a sweep story to
   it. The brief's "25 in 57s" is the hub clock; the 25-commit committer
   block spans 68s. Pooling either pair manufactures a rate.
4. **Cross-check hub order against first-parent order at freeze.** Here
   they agree 20/20 on the allocated subset (E2), with the 5
   interspersed commits (4× SL-PLAN round 28 + git1 double-landing)
   visible only in first-parent order. A cheap concordance that flags a
   misattributed sha or mis-ordered note batch instantly.
5. **State first-try at its proven coverage.** Single in-repo commit +
   direct delivery proves no in-repo FIX round; it does not prove no
   hub FIX note (E3). Quote both halves or neither — "landed first-try
   in git; hub note chain not in clone" is the honest form. (Brief, B:
   the only round-2 FIX recovery named at freeze is git5's READY row,
   a different row on a different clock.)

**Winner: rule 1 first** — it is the only step that distinguishes this
wave's clean direct delivery (20/20 paths, stable blobs) from last
wave's carrier-only flip for this same seat, at flip time, for the cost
of one path/blob check in the lander.

Honest negatives: SEEN/BURST/mirror/READY instants and any hub FIX state
for `t_261212015036d91763` are absent from this clone (E1/E3); the
row-id-derived instant is labelled derived wherever used. Hub LANDED
instants are brief-supplied (B) and were cross-checked only for order
and lag consistency against measured committer times (E2), not against
a hub DB. The five interspersed commits' hub instants are not in the
allocation (B), so their lags are not computed. Whether any seat's
hub note chain contains a FIX round is unknowable from this clone and
is not claimed either way.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave27-landing-1212.md`
  (must be ≥5; output recorded on the row READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave27-landing-1212.md`
  (must exit 0, no STALE line).
- Suite: `python3 -m pytest -q` (whole suite; this row changes no code).
- Only this file added: `git status --short` shows only
  `studies/git30-wave27-landing-1212.md` (harness config edit
  restored before commit, never committed; local gates file kept
  outside the repo and removed from the tree).

## FILES

studies/git30-wave27-landing-1212.md (new)

## READY line

READY burst/t_261212023511392934 — sha is the commit carrying this file,
recorded on the row note with the CHECK and suite outputs above.
