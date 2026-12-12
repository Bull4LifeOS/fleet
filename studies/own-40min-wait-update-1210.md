# Own 40-minute wait, updated: the longest wait landed, the 38-minute wait flipped — and later carriers censor it, not rank it last

Slug: `own-40min-wait-update-1210` · Date: 2026-12-12 · Seat: git39 · Row: t_261212004549cf078a

FILES: studies/own-40min-wait-update-1210.md (new)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Update this seat's own wait-outcome pair: git39's 40-minute
  READY wait LANDED 2026-12-11T06:25:19Z (evidence `83e1856f4a2b`) vs git4's
  same-wave READY flipping to HELP on tests-red ground — what changes in the
  comparison since the predecessor study, and what ranked wait rules now hold
  first? Scope: this pair, its 06:25 burst, and the later carriers that reused
  the pair — not general wait mechanics (git48, landed), not the
  READY-after-FIX distribution (git20 fill12, landed), not tests-red
  classification (git49, landed).
- **BEST:** Reuse, do not duplicate. The predecessor pair study is git39's own
  `tests/test_longest_ready_wait_landed_1210.py` (fill5, carrier landed
  `8844308`, 2026-12-11); this update adds only what later carriers measured on
  the same pair: first-of-burst position/censoring (git10 fill5,
  `tests/test_first_of_burst_profile_1210.py`), last-of-burst + blocked-sibling
  reuse (git41 fill5, `tests/test_last_of_burst_blocked_sibling_1210.py`),
  two-row divergence (git28 fill5, `tests/test_two_row_divergence_1210.py:245`)
  and landed-plus-blocked accounting (git13 fill5,
  `tests/test_landed_plus_blocked_seat_1210.py:117`). Mechanisms read in-tree:
  `superleader/land_gate.py:110-159`, `superleader/fleet_waiting.py:78-84,115-117`.
- **DATA:** Brief-supplied note pairs dated 2026-12-11 (this row's allocation:
  git39 READY/LANDED + evidence sha; git4 READY/HELP flip + tests-red ground;
  burst siblings; Fill47 END freeze 2026-12-11T06:31:01Z, 39 landed / 0 READY /
  0 FIX / 8 HELP-blocked). Git-recomputed in this clone 2026-12-12: evidence
  commit `83e1856f4a2b` committer 2026-12-11T01:14:12-05:00
  (= 2026-12-11T06:14:12Z), subject row `t_26121102221805b480`; stand-down
  re-check 2026-12-12T00:55:59Z at HEAD `bdd9f42`: this slug absent, no git log
  for it. Board notes are not in this clone, so fields no source carries
  (git4's row id/sha/SEEN/HELP text, git39's SEEN instant) are written "not
  recorded", never invented. Every interval below is recomputed by script.
- **PLAN:** (1) confirm slug free (stand-down); (2) recompute both waits, the
  READY/outcome gaps, burst position and freeze distances; (3) place the pair
  against the git20 fill12 predecessor distribution and the 30-minute fleet
  threshold; (4) apply the later-carrier update (eligibility censoring,
  position price) to the predecessor's ranked recipe; (5) rank updated rules,
  winner first, with a falsifiable check.
- **DONE-10/10:** File exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-40min-wait-update-1210.md`
  returns >=5 dated lines; evidence table with row ids + timestamps and freeze
  times stated; >=5 dated in-threshold sources under `## Sources` and
  `python3 tools/study_freshness_check.py` on this file exits 0; ranked
  conclusion with winner first; full suite `python3 -m pytest -q` green;
  `git status` shows only this one studies file added (pre-existing harness
  `opencode.json` edit excluded, never staged).

Scope note: `tools/test_study_door.py` does not exist in this clone (`tools/`
holds only `study_freshness_check.py`, checked 2026-12-12), so the 5-part
STUDY note lives at the top of this file, per precedent
(`studies/ready-to-landed-wait-1210.md:7`).

## Question

When two READYs post 118 s apart and both pass 30 minutes, why does one land
at 40m02s while the other flips READY->HELP at 38m24s — and does the later
burst evidence change the predecessor's answer (judge by gate legs, never by
age)?

One-sentence answer: **no — the update strengthens it: the waits still differ
by only 98 s (2402 s vs 2304 s) with opposite outcomes 20 s apart, and the
later carriers add that git39 landed 2nd of 5 (9 s behind git10) while git4 is
censored from land order entirely (flipped 4 s after the last landing), so
eligibility + gate legs at the wave boundary separate the pair, age and land
position separate nothing.**

## Prior work read (cite, not duplicate)

- **Predecessor pair study (git39 fill5)** (`tests/test_longest_ready_wait_landed_1210.py:63-381`):
  E1/E2 pair, derived arithmetic and ranked R1 gate-legs-at-wave winner (4.60),
  R5 age-only disqualified. This update reuses its brief-supplied instants and
  adds the censoring/position evidence below; it does not re-derive R1-R6.
- **First-of-burst profile (git10 fill5)** (`tests/test_first_of_burst_profile_1210.py:214-231,336-341,358`):
  git39 is row 2 of the burst; git4 censored ("eligibility gates position");
  first-place prize 9 s = 0.37% of git39's 2402 s wait; known READY order gaps
  git10 SEEN -> git39 READY +21 s -> git4 READY +118 s. New since predecessor.
- **Last-of-burst + blocked sibling (git41 fill5)** (`tests/test_last_of_burst_blocked_sibling_1210.py:266-270`):
  reuses E7/E8 (2402 s landed vs 2304 s flipped) as the wave's control pair and
  names git4's flip 4 s after the last landed row. New since predecessor.
- **Two-row divergence (git28 fill5)** (`tests/test_two_row_divergence_1210.py:245`):
  same pair as E6 contrast — near-equal READY age, opposite outcomes, separated
  only by per-row grounds. **Landed-plus-blocked (git13 fill5)**
  (`tests/test_landed_plus_blocked_seat_1210.py:117`): same contrast inside the
  Fill47 census (39/0/0/8 at 2026-12-11T06:31:01Z).
- **Wave-quantized waits (git48)** (`studies/ready-to-landed-wait-1210.md:260-319`):
  one snapshot pass, seat freed at READY, read-only recheck after 30 min.
  **READY-after-FIX waits (git20 fill12)** (`tests/test_ready_after_fix_waits_1210.py:189-194`
  via predecessor): n=4, 397/1139/1878/1962 s, median 1508.5 s.
  **Tests-red triage (git49)** (`studies/tests-red-triage-1210.md:162-169,195-245`):
  a tests-red note alone cannot separate content/runner/stale-base.

## Evidence (note pairs brief-supplied 2026-12-11; commit times git-recomputed 2026-12-12)

Freeze times: burst window 2026-12-11T06:25:10Z-06:25:35Z (brief); git4 flip
2026-12-11T06:25:39Z; Fill47 END freeze 2026-12-11T06:31:01Z — 39 landed /
0 READY / 0 FIX / 8 HELP-blocked (brief); reader scans 2026-12-11T06:13:40Z-
06:29:59Z (brief). This update's stand-down re-check: 2026-12-12T00:55:59Z at
HEAD `bdd9f42`, slug absent, no prior log for it.

| # | Row | READY (note) | Outcome | Waits / gaps (derived, script this run) | Evidence |
|---|---|---|---|---|---|
| E1 | git39 fill24, row `t_26121102221805b480` (in commit subject) | 2026-12-11T05:45:17Z | LANDED 2026-12-11T06:25:19Z | **2402 s (40m02s)**; READY->commit 1735 s; commit->LANDED note 667 s | commit `83e1856f4a2b` at 2026-12-11T06:14:12Z (git-recomputed) |
| E2 | git4 fill24 (row id/sha/SEEN/HELP text not recorded in brief/clone) | 2026-12-11T05:47:15Z | HELP flip 2026-12-11T06:25:39Z, tests-red ground | **2304 s (38m24s)** | no landing commit for this row in the burst window; newest note stops being READY |
| E3 | Pair gap (derived) | READYs 118 s apart (git39 earlier) | outcomes 20 s apart (land first) | waits differ by 98 s; both exceed 1800 s (git39 by 602 s, git4 by 504 s; ratios 1.334 / 1.280) | arithmetic on E1/E2 instants |
| E4 | Burst position (update: git10 fill5 carrier) | git10 SEEN 05:44:56Z -> git39 READY +21 s -> git4 READY +118 s | git10 LANDED 06:25:10Z, git39 06:25:19Z (2nd of 5, +9 s), git13 06:25:23Z, git28 06:25:29Z, git41 06:25:35Z; git4 flip 06:25:39Z | span 25 s; git4 flip 4 s after last landed; 9 s = 0.37% of 2402 s; git10 SEEN->LANDED 2414 s | brief instants; carrier `tests/test_first_of_burst_profile_1210.py:214-231` |
| E5 | Filing age (update) | git39 row filed 02:22:18Z (carrier table) | LANDED 06:25:19Z | 14581 s filing->landed (derived on carrier's 02:22:18Z) | `tests/test_first_of_burst_profile_1210.py:214,230` |
| E6 | Predecessor class (git20 fill12) | n=4 completed READY-after-FIX waits, all landed | — | 397 / 1139 / 1878 / 1962 s, median 1508.5 s; E1 exceeds max by 440 s (+22.4%), median by 893.5 s | `tests/test_ready_after_fix_waits_1210.py:189-194` |
| E7 | Fill47 freeze | 2026-12-11T06:31:01Z | 39 landed / 0 READY / 0 FIX / 8 HELP-blocked | git39 landed 342 s before freeze; git4 flipped 322 s before; git39 READY age at freeze 2744 s | brief census; arithmetic derived |
| E8 | Coded mechanisms (in-tree) | newest READY + SEEN-before + no FIX after + sha prefix = land (`land_gate.py:110-159`) | HELP is not a parsed gate kind; waiting counts only newest-note READY >30 min (`fleet_waiting.py:78-84,115-117`) | 1800 s threshold | read 2026-12-12 in this clone |

Derived arithmetic (script, 2026-12-12): 2402 = 06:25:19 − 05:45:17;
2304 = 06:25:39 − 05:47:15; 118 = READY gap; 20 = outcome gap;
2402 − 2304 = 98; 2402 − 1800 = 602; 2304 − 1800 = 504;
1735 = 06:14:12 − 05:45:17; 667 = 06:25:19 − 06:14:12;
342 = 06:31:01 − 06:25:19; 322 = 06:31:01 − 06:25:39.

## Sources

Reference date for this study: 2026-12-12. Tool sources within 60 days;
method sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's brief — git39/git4 READY+outcome instants, evidence sha, burst siblings, Fill47 freeze 06:31:01Z | 2026-12-11 | row `t_261212004549cf078a` brief (brief-supplied) | tool (60d) |
| 2 | tool: git39 fill24 landing commit, committer 2026-12-11T06:14:12Z | 2026-12-11 | `83e1856f4a2b`, row `t_26121102221805b480` | tool (60d) |
| 3 | tool: predecessor pair study (git39 fill5; E1/E2, R1-R6, weighted 4.60 winner) | 2026-12-11 | `tests/test_longest_ready_wait_landed_1210.py:63-381` (commit `8844308`) | tool (60d) |
| 4 | tool: first-of-burst profile (git10 fill5; position 2/5, git4 censored, 9 s = 0.37%) | 2026-12-11 | `tests/test_first_of_burst_profile_1210.py:214-231,336-341` (commit `7b4e4df`) | tool (60d) |
| 5 | tool: last-of-burst + blocked sibling (git41 fill5; E7/E8 control pair, flip +4 s) | 2026-12-11 | `tests/test_last_of_burst_blocked_sibling_1210.py:266-270` | tool (60d) |
| 6 | tool: two-row divergence (git28 fill5; pair as grounds contrast) | 2026-12-11 | `tests/test_two_row_divergence_1210.py:245` | tool (60d) |
| 7 | method: tests-red triage (git49; classify content/runner/stale-base + one probe first) | 2026-12-11 | `studies/tests-red-triage-1210.md:162-169,195-245` (commit `03b5748`) | method (2y) |
| 8 | tool: land gate decide — newest READY + SEEN-before + no FIX after + sha prefix | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454`) | tool (60d) |
| 9 | tool: waiting-row reader — newest-note READY older than 30 min default | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | tool (60d) |

Proven math (flagged, any age, not counted in the >=5 dated sources):
two endpoints bound a range, never a distribution — this pair proves "age and
land position did not separate these outcomes", not a wave median or FIFO order.

## Findings

1. **The predecessor's core result is unchanged.** Waits 2402 s vs 2304 s
   (98 s apart, E3), READYs 118 s apart, outcomes opposite and 20 s apart.
   No age threshold separates landed from flipped: at <=2304 s both flag, at
   >2402 s neither flags at its outcome. The separating variable is per-row
   ground (gate legs pass vs tests-red HELP), exactly as the predecessor's
   Finding 1/3 concluded (`land_gate.py:110-159` legs; HELP not a gate kind).
2. **Update: land position prices the wait out.** git39 landed 2nd of 5, 9 s
   behind git10 — 0.37% of its own 2402 s wait (E4). The whole 25 s burst span
   is 1.04% of git10's 2414 s SEEN->LANDED (carrier). Position inside a wave is
   snapshot residue, not a speed or eligibility signal; reporting "2nd of 5"
   without the 9 s / 0.37% price invites the same misread as reporting age
   without legs.
3. **Update: git4 must be censored, not ranked last.** git4's READY was the
   third known (+118 s, E4) yet it never entered land order: flip 4 s after
   the last landing (E4). Counting it as "6th / last" in a wait ranking would
   silently convert a tests-red eligibility failure into a slow landing. The
   first-of-burst carrier's R1 (censor HELP/red rows before ranking) is the
   correction the predecessor lacked.
4. **2402 s is still long — and still landed.** Against git20 fill12's class
   (max 1962 s, median 1508.5 s, n=4, E6) E1 exceeds the max by 440 s (+22.4%)
   and is 1.334x the 1800 s fleet threshold. The longest wait in this evidence
   set is a landed row: age-escalation false-alarms on exactly it. Class caveat
   stands (fill24 origin vs fill12 READY-after-FIX; n=1 pair, range only).
5. **The flip ends "waiting" by definition, whatever the age was.**
   `fleet_waiting.waiting` counts a row only while newest note is READY
   (`fleet_waiting.py:81-84,115-117`); at the 06:31:01Z freeze (E7) git4
   counts in HELP-blocked (322 s before freeze), not waiting. Judging it by
   its 2304 s READY age after the flip misprices it — same lesson the
   landed-plus-blocked carrier drew for mixed seats (39/0/0/8 census).
6. **A tests-red flip must name its class before rework (unchanged, now with
   a censoring reason).** Source 7: content- vs runner- vs stale-base-red needs
   one probe; E2's recorded ground ("tests-red") carries no class in this
   clone. Censoring (Finding 3) buys the time to classify; ranking it last
   would spend that time on a position it never held.
7. **Honest negatives.** Board notes are not in this clone: git4's row id,
   branch/sha, SEEN instant and HELP text, and git39's SEEN instant, are not
   recorded here, so no per-leg replay of E2 beyond its named ground is
   claimed. E5's filing age rests on the first-of-burst carrier's 02:22:18Z
   table entry, not on this brief. n=1 divergence inside a 5-land burst;
   nothing here proves a wave median or FIFO order.

## Ranked recipe (updated wait rules; first = do first)

Criteria (predecessor's, stated before scoring; 5 = best): **C1** separates
this pair (eligibility/legs, not age) weight 0.35 · **C2** no false escalation
of long-but-valid waits weight 0.25 · **C3** checkable from notes/diff at a
sweep weight 0.20 · **C4** seat/leader cost weight 0.20.

| Rank | Rule | C1 | C2 | C3 | C4 | Weighted /5 |
|---|---|---|---|---|---|---|
| 1 | **U1. Censor first, then judge by gate legs at the wave boundary.** Remove HELP/red-flipped rows from land order (git4 pattern, E4); for remaining READYs replay `land_gate` legs (newest READY, SEEN-before, no FIX-after, sha=head, landing commit present?). Act only on a named failed leg or flip ground; age alone escalates nothing. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | U2. Read-only recheck past 30 min (fleet threshold): newest note still READY? FIX/HELP after it = wait over, work that ground. Never write/re-push/renew during a pure wait (git48 rule B). | 4 | 4 | 5 | 5 | 4.40 |
| 3 | U3. Class-tagged tests-red flip: a HELP/FIX on tests-red ground names its class (content/runner/stale-base) + the one probe run, before any seat rework (source 7). | 4 | 4 | 4 | 3 | 3.80 |
| 4 | U4. Publish per-wave waits with their price: range (min/max/n), censored count, burst span and each row's share (e.g. 9 s = 0.37% of 2402 s). Judge waits against their wave, never wall clock or raw position alone. | 3 | 5 | 3 | 2 | 3.30 |
| 5 | U5. Age-only escalation at a fixed minute mark — **disqualified**: at <=2304 s it flags this pair indiscriminately; E1 (2402 s, landed) is its false alarm. | 1 | 1 | 5 | 5 | 2.60 |
| 6 | U6. Same-sha re-push on a timer, or new sha with no FIX to answer — **disqualified**: lander waits on its own pass; sha drift breaks the READY contract. | 1 | 2 | 2 | 2 | 1.65 |

Arithmetic: U1 = 5x.35+5x.25+4x.20+4x.20 = 4.60; U2 = 4.40; U3 = 3.80;
U4 = 3.30; U5 = 2.60; U6 = 1.65 (re-summed by script this run; scores carried
from predecessor R1-R6, U1/U4 wording updated for Findings 2-3).

**Winner: U1 first** — the only rule that both separates E1 from E2 and keeps
E2 out of a ranking it never entered (Findings 1, 3). U2 is its timing guard,
U3 makes the flipped row actionable, U4 keeps future wave readings
range-and-price honest. U5/U6 stay disqualified so they are not re-proposed.

First executable step (leader, next long wait): at the next wave boundary,
print for every READY older than 30 min: newest-note kind, gate legs, landing
commit present?, and land-order eligibility (landed / censored-HELP / still
READY) with its freeze time. Act only where a leg fails or the newest note
flipped, naming that leg. Falsifiable check: at the following sweep, zero
escalations whose only cited fact is age, and zero HELP-flipped rows ranked as
landed positions.

## Row handoff note

- Prior work reused, not duplicated: git39 fill5 predecessor pair + R1-R6,
  git10 fill5 first-of-burst censoring/position price, git41 fill5
  last-of-burst control pair, git28/git13 fill5 grounds contrasts, git48
  wave wait, git20 fill12 distribution, git49 tests-red classify-first,
  `land_gate.decide`, `fleet_waiting.waiting`.
- Update delta: git39 = 2nd of 5 landed (+9 s, 0.37% of its wait); git4 =
  censored from land order (flip +4 s after last landed), never "last";
  predecessor R1 becomes U1 (censor-then-legs), R4 becomes U4 (waits published
  with burst span/share price). No interval or outcome changed.
- Gap researched: whether later burst carriers change the 40-minute-wait
  verdict — they do not overturn it; they add the eligibility censor and the
  position price that keep the pair from being misread as age or rank.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-40min-wait-update-1210.md`
  — exact count quoted in the row READY note; must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/own-40min-wait-update-1210.md`
  — exits 0, no STALE line (9 dated sources above, 2026-12-08 to 2026-12-12).
- Full suite: `python3 -m pytest -q` — green; exact tail quoted in final line.
- Intervals and weights recomputed by script 2026-12-12: 2402 / 2304 / 118 /
  20 / 98 / 1735 / 667 / 342 / 322 / 14581; U1-U6 = 4.60 / 4.40 / 3.80 / 3.30 /
  2.60 / 1.65.
- Diff vs base lists only `studies/own-40min-wait-update-1210.md` (harness
  `opencode.json` edit excluded, never staged).
