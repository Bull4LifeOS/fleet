# Gates: W-world-g20 (t_261216044709e9d4ae) — quest detail card with stage history

Row: t_261216044709e9d4ae · Piece: world_lab/pieces/quest-card · Tests: world_lab/test/quest-card.test.mjs
Scope: `questCard(quest, opts)` expands one contract Quest record — region (valid record region verbatim;
missing/invalid region derived by the producer's keyword rules in `tools/snapshot.py:60-80`, fallthrough
R8 with the reason counted), stage (`status` verbatim, validated against the contract enum), age at a
pinned read time (no wall clock), owner-or-none (`assignee`), sitting/age-heat extended from the landed
quests piece at the pinned read age, and stage history read from replay deltas (or a ReplayBuffer diffed
by seq) for that row id only. Pure: no I/O, no clock, no state; frozen outputs; malformed input never crashes.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — the card shows region (unmapped->R8 + reason counted), stage, age at a pinned read time, and owner-or-none, each with source
  CHECK: cd world_lab && T=$(node --test test/quest-card.test.mjs 2>&1) && printf "card ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -c "^ok .*card shows region") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: card ok=1 filefail=0
  EVIDENCE: card ok=1 filefail=0 (direct run 2026-12-16)

- [x] G2: regionOf — valid record region verbatim, snapshot R8 is the producer fallthrough, missing/invalid region derives by producer keyword priority then R8, reasons counted in the cards summary
  CHECK: cd world_lab && T=$(node --test test/quest-card.test.mjs 2>&1) && printf "region ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -cE "^ok .*(regionOf|unmapped.*counted)") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: region ok=3 filefail=0
  EVIDENCE: region ok=3 filefail=0 (direct run 2026-12-16; tests 2,3,4 matched)

- [x] G3: DONE-WHEN 2 — stage history lists exactly the journal stage events for that row id in order with dwell per stage; other rows never leak in
  CHECK: cd world_lab && T=$(node --test test/quest-card.test.mjs 2>&1) && printf "history ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -cE "^ok .*(exactly the journal stage events|other rows)") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: history ok=2 filefail=0
  EVIDENCE: history ok=2 filefail=0 (direct run 2026-12-16)

- [x] G4: DONE-WHEN 3 — a row with no journal history shows 'no reader yet', counted, with no invented timeline
  CHECK: cd world_lab && T=$(node --test test/quest-card.test.mjs 2>&1) && printf "no-reader ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -c "^ok .*no reader yet") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: no-reader ok=1 filefail=0
  EVIDENCE: no-reader ok=1 filefail=0 (direct run 2026-12-16)

- [x] G5: DONE-WHEN 4 — a landed->todo regression renders as its own re-opened history entry, never hidden
  CHECK: cd world_lab && T=$(node --test test/quest-card.test.mjs 2>&1) && printf "reopened ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -c "^ok .*re-opened") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: reopened ok=1 filefail=0
  EVIDENCE: reopened ok=1 filefail=0 (direct run 2026-12-16; remove+recreate and void->todo shapes also pinned in the reviewer-edges test)

- [x] G6: replay integration — the landed ReplayBuffer diffed by seq yields the same stage events as the delta journal route (one stage change per row per delta; intra-delta collapse pinned in the reviewer-edges test)
  CHECK: cd world_lab && T=$(node --test test/quest-card.test.mjs 2>&1) && printf "replay ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -c "^ok .*ReplayBuffer") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: replay ok=1 filefail=0
  EVIDENCE: replay ok=1 filefail=0 (direct run 2026-12-16)

- [x] G7: real snapshot — 100 cards match a plain oracle (id/stage/owner/age/region counts), unmapped R8 = 51, no-reader = 100, events = 0, sitting extended from the quests piece
  CHECK: cd world_lab && T=$(node --test test/quest-card.test.mjs 2>&1) && printf "snapshot ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -c "^ok .*plain oracle") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: snapshot ok=1 filefail=0
  EVIDENCE: snapshot ok=1 filefail=0 (direct run 2026-12-16)

- [x] G8: DONE-WHEN 5 — bench prints one JSON line {"piece":"quest-card",...} with quests carded, history events read, no-reader count and ms to build all cards
  CHECK: cd world_lab && node pieces/quest-card/bench.mjs
  EXPECT: {"piece":"quest-card"
  EVIDENCE: {"piece":"quest-card","builds":1000,"quests_carded":100,"history_events_read":0,"no_reader_count":100,"unmapped_r8_count":51,"reopened_count":0,"sitting_count":6,"ms":0.513,"ms_per_card":0.005,"cards_seen":100000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}} (direct run 2026-12-16; three runs quoted in README)

- [x] G9: the full quest-card test file passes (every rule: pinned age, owner-or-none, malformed inputs, purity/frozen outputs, bench JSON line)
  CHECK: cd world_lab && node --test test/quest-card.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 16 | # fail 0

- [x] G10: DONE-WHEN 6a — the whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 658 | # pass 658 | # fail 0 (direct run 2026-12-16, after npm ci --ignore-scripts)

- [x] G11: DONE-WHEN 6b — python3 -m pytest -q passes, and no edit outside FILES (world_lab/pieces/quest-card/, world_lab/test/quest-card.test.mjs)
  CHECK: git status --short && python3 -m pytest -q 2>&1 | tail -1
  EXPECT: only FILES paths listed; pytest passed line
  EVIDENCE: git status shows only ?? world_lab/pieces/quest-card/ and ?? world_lab/test/quest-card.test.mjs; pytest: 6152 passed, 4 skipped, 868 xfailed in 128.49s (direct run 2026-12-16, post-fix)

- [x] G12: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/quest-card/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G13: README states the API, bench numbers measured, tests, and CONTRACT ASKs (journal enumeration, READY/landed fields, claimed_at, shared regionOf)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/quest-card/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G14: at least 2 sub-agent calls on this row (reader fan-out before build, checker + reviewer reader after)
  CHECK: manual — record session ids in EVIDENCE
  EXPECT: >=2 sub-agent calls recorded
  EVIDENCE: 4 readers before build (ses_d82d09e80ffeqajNFH8K5Jnnmi, ses_d82d09e7effeztRX7dMsvqeket, ses_d82d09e65ffe2UfpLq77vwGarB, ses_d82d09e61ffexmbLo30FPOhoNF); checker ses_d82cc4ec7ffeuhjFtMGqrjEURC + reviewer ses_d82cc4ec3ffeZ25zzucDgi8df1 after first build (findings F1-F13, all fixed); post-fix checker ses_d82bf21c3ffedMWKiFdlWhpEQ6 verified F1-F12 fixed

- [x] G15: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216044709e9d4ae
  EVIDENCE: (this commit) t_261216044709e9d4ae: quest-card piece — quest detail card with stage history
