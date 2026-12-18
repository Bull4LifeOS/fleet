## INTENT
Finish the noise-calibrated keep gate in superleader/pass_ledger.py with the two row-level ledgers the Take first of docs/research/sl-q16.md names: the held-out rows a candidate change newly fixed beside the rows it newly broke, so the gate prices collateral loss against the parent's measured self-noise instead of an aggregate meter; CONFIRMED ErrorBook-RSI measured gains of 16.3% vs 10.5% newly solved (p<0.0001) with regressions of 17.8% vs 20.1% above the 13.0% self-noise producing negative held-out net change, where collateral loss governs held-out variance (rho = -0.91) while pure loss gating achieves 0.0 pp.

## OPEN ROWS
none. Landed SL-KIT r5 K15 KEEP-GATE built the held-out split, the control-priced self-noise and the broken share this row extends, not an open row.

## DONE WHEN
- Extend `keep_gate(parent_runs, child_run, selected)` at superleader/pass_ledger.py:696 to return the two ledgers as sorted row-id lists beside the existing keys: `newly_fixed` (held-out rows failing in every parent run and passing in the child) and `newly_broken_rows` (the rows behind the existing `newly_broken` share: passing in every parent run and failing in the child), plus `net_change` equal to `len(newly_fixed) / total - newly_broken`; the fail-closed early returns (:747-761) carry the new keys as `None` and `[]` so `record_keep_gate` (:811) stays JSON-safe. In `test_keep_gate_names_the_rows_it_fixed_and_the_rows_it_broke`, reuse the planted fixtures at tests/test_sl_kit_k15_keep_gate.py:26-44 and assert `newly_fixed == ["x4", "x5"]`, `newly_broken_rows == ["x2", "x3"]`, `net_change == 0.0` while the noisy x6 lands in neither ledger, and the decision stays `revert` with the reason still naming newly broken above self-noise. Red before: only the share exists and the row lists do not.
- In `test_keep_gate_names_both_ledgers_on_a_kept_change`, reuse the kept planted case at tests/test_sl_kit_k15_keep_gate.py:69-79 and assert `newly_fixed == ["x3"]`, `newly_broken_rows == []`, `net_change == 1/3` and `decision == "keep"`, so a kept change records which held-out rows produced its gain. Red before: the change is kept with no row-level record of either ledger.
- In `test_keep_gate_ledgers_stay_empty_on_a_flat_child`, reuse the flat planted case at tests/test_sl_kit_k15_keep_gate.py:95-103 and assert both ledgers are empty, `net_change == 0.0` and the reason text is unchanged, while every other current assertion in tests/test_sl_kit_k15_keep_gate.py holds with no edit, so naming the ledgers changes no verdict. Red before: the ledgers do not exist.

## FILES
- superleader/pass_ledger.py (extended)
- tests/test_sl_kit_k15_keep_gate.py (extended)

## CHECK
python -m pytest -q tests/test_sl_kit_k15_keep_gate.py