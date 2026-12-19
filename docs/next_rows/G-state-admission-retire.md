## INTENT
Retire superleader/state_admission.py, the admission gate that validates a row's envelope (read_at, versions, check) before its pin may steer routing. Its only importer is superleader/routing.py, and that envelope path is exercised by nothing live: no routing caller outside this row's own deleted tests passes an envelope (tests/test_sl_kit_k3_state_admission.py:3 imports routing and passes envelopes at :211 and :248, and that test is deleted with the row), tests/test_routing.py and tests/test_routing_edge.py never touch envelopes, and none of the measured seat-time gaps names envelope admission. The row deletes the module and strips routing's import and admit call, leaving routing's ranking, verdict and refusal behaviour exactly as they are.

## OPEN ROWS
none touching these files: the research notes do not name state_admission, RUNNER-HOUR-CUT does not touch them, and the exam case tests/test_exam_c10_weak_model_route.py and tests/test_review_8_14.py import routing without envelopes, so their files stay untouched.

## DONE WHEN
- superleader/state_admission.py is deleted together with its tests tests/test_state_admission.py and tests/test_sl_kit_k3_state_admission.py, and a grep over superleader/, burst/, study/ and .github/ finds no remaining import of it.
- superleader/routing.py keeps its public route and verdict behaviour but loses the envelope admission: the import at routing.py:21 and the admit call inside _admitted_pin (routing.py:93) go, so a row's optional pin is used without admission evidence exactly as the legacy bare-pin path behaved; tests/test_routing.py and tests/test_routing_edge.py pass without edits.
- `python -m pytest -q tests/` passes as the whole suite, including the routing-importing exam and review-path tests.

## FILES
- superleader/state_admission.py
- superleader/routing.py
- tests/test_state_admission.py
- tests/test_sl_kit_k3_state_admission.py

## CHECK
python -m pytest -q tests/
