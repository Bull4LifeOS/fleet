# STUDY note — A-fleet-rate-retire (t_261219114554e8cee9)

## ASKS
What single change does this row still need? The lead returned the row because the last attempt (commit f3d87d2a) changed `opencode.json`, a file outside the brief's FILES (which list only the four fleet_rate deletions: `superleader/fleet_rate.py`, `tests/test_fleet_rate.py`, `tests/test_fleet_rate_edge.py`, `tests/audit/test_fleet_rate_audit.py`). Restore `opencode.json` to its pre-attempt content and leave everything else — the committed fleet_rate deletions, the green suite, the absence of imports — untouched.

## BEST
Revert `opencode.json` byte-for-byte to its f3d87d2a^ / origin/main content (the minimal beam-contributor config). Do not re-add `fleet_rate` or its tests, do not touch any other file, and add no caps, limits, or rules the brief did not ask for (class 11).

## DATA
- `git show f3d87d2a --stat`: `opencode.json | 2 +-` (the only non-fleet_rate change in the attempt).
- `git diff f3d87d2a^..f3d87d2a -- opencode.json`: before = `{"$schema": "...", "model": "opencode-go/beam-contributor", "small_model": "opencode-go/beam-contributor", "provider": {"opencode-go": {"options": {"apiKey": "{env:OC_KEY}"}}}}`; after = the long nemotron config adding `mcp`, `permission`, `agent` sections.
- `git show f3d87d2a^:opencode.json` == `git show origin/main:opencode.json` (both beam-contributor).
- `git grep -nE "(from|import).*fleet_rate" -- superleader tests` → exit 1 (no matches; fleet_rate has no remaining importers).
- `superleader/fleet_rate.py` and its three test files are not tracked (deleted and committed in f3d87d2a and earlier).
- `python3 -m pytest -q tests/` → 6140 passed, 4 skipped, 819 xfailed (suite green).

## PLAN
1. Write this STUDY note (before the first code edit, per FIRST-GO).
2. Restore `opencode.json` to the beam-contributor content (`git checkout f3d87d2a^ -- opencode.json`).
3. Verify: `opencode.json` matches origin/main; `git grep fleet_rate` prints nothing; `python3 -m pytest -q tests/` stays green.
4. Commit: `git add -A && git commit -m "t_261219114554e8cee9: revert opencode.json change outside the row's FILES"`.

## DONE-10/10
- `opencode.json` restored to pre-f3d87d2a (beam-contributor) content.
- No `fleet_rate` import remains in `superleader` or `tests`.
- Full suite green: 6140 passed, 4 skipped, 819 xfailed.
- Commit references the row id; the study note is the only file added (required by FIRST-GO); no keys, tokens, passwords, or person/account/company names committed.
