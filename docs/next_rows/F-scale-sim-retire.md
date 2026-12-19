# F-scale-sim-retire.md: retire the kit-scale simulator nothing runs

## INTENT
Retire superleader/scale_sim.py, a seeded, stdlib-only, deterministic discrete-tick simulation of the kit at 10/100/1000 agents (the landed/ticks/idle_share/duplicate_claims/scope_conflicts/stall_detect_ticks and rank_ms measures, an optional markdown CLI), because nothing in the live harness runs it: a census of main 67fb818f found no caller in burst/, study/, .github/, superleader/ (its own self-import only), no howto page names it, and it is not one of the measured gaps this round measures (47 % of seat time left a commit, 41 % of doors ended with no change - kimi-k3.1-pro alone 34.5 h in 109 tries, median 30 min per refused try - a first write mid-turn at the median 1560 s). The kit's real capacity evidence comes from its own live pieces - burst/supervisor.py's per-turn loop, the probe and the meter's first-write line - not from a simulation nothing reads; the research note docs/research/sl-q14.md stays as history. A simulation nothing runs and nothing reads is code that gains nothing.

## OPEN ROWS
none among filed rows names superleader/scale_sim.py or tests/test_sl_kit_k7_scale_sim.py. The F-line retire rows filed at feed a523944c (F-pass_ledger-retire, F-rule_ledger-retire) name pass_ledger.py and rule_ledger.py; the review and routing retire rows were dropped at feed 32535e18 and remain unnamed by any open row, so neither touches this row. No open row filed in rounds 71-87 names the scale_sim module or its test file. Every other open row's FILES names nothing in this row's set: I-agent-run (agent_run.py, round ~70), A-finding-ledger-retire (finding_ledger.py plus a review.py edit, rounds 81/87, fed at 67fb818f and 29b03945), D-loop-meter-retire (cli.py, loop.py, meter.py..., filed at e996057f), D-leaderboard-cluster-retire (filed at e996057f), C-landing-verify/recover-retire (landing_verify.py, landing_recover.py, tests/test_validate_next_rows.py, fed at 67fb818f), E-model-score-retire (model_score.py family, fed at 32535e18), E-opencode-adapter-retire (opencode_adapter.py, fed at 32535e18). The round-70 pace and precompact retire rows landed (9103fb22, fdb3ef33); F-queue-wire landed (a85b0e17) and F-queue is live; the staged round-85 H sibling row (H-worktree-retire, unfiled on this branch) names worktree files only.

## DONE WHEN
- superleader/scale_sim.py is deleted and `git grep -nE "scale_sim" -- superleader burst study .github tests` prints nothing: no module imports it and no test imports it (the only other reference in repo is one prose line in docs/research/sl-q21.md, which is not a page this row owns and stays stale as history).
- tests/test_sl_kit_k7_scale_sim.py is deleted with it; no other test file imports scale_sim (grep across tests/ confirms each superleader import of scale_sim is inside that one file).
- `python -m pytest -q` passes whole: no superleader/ module referenced scale_sim, no hoe page pins it, so no docs or manifest edits are needed.

## FILES
- superleader/scale_sim.py (deleted)
- tests/test_sl_kit_k7_scale_sim.py (deleted)

## CHECK
python -m pytest -q
