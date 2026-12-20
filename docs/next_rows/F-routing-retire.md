INTENT: Retire superleader/routing.py, the seat router whose only references are docs/howto/queue.md and docs/research; burst/supervisor.py and study/worker.py never import it and the board assigns seats itself, so nothing needs it.
OPEN ROWS: none known - no open row names these files (SL-PLAN rounds 74-82 run on other letters' lines).
DONE WHEN:
- superleader/routing.py and its tests (test_routing.py, test_routing_edge.py, test_git9_routing_nan_cost_1215.py, test_git16_routing_nan_cost_1215.py, test_git20_routing_nan_cost_cycle501_1215.py, test_git39_routing_huge_int_coercion_cycle495.py, test_review_8_14.py, test_sl_kit_k3_state_admission.py, test_exam_c10_weak_model_route.py) are deleted.
- docs/howto/queue.md no longer names superleader/routing.py.
- tests/retired_modules.txt gains the line superleader/routing.py.
- python -m pytest -q passes.
FILES:
- superleader/routing.py
- tests/test_routing.py
- tests/test_routing_edge.py
- tests/test_git9_routing_nan_cost_1215.py
- tests/test_git16_routing_nan_cost_1215.py
- tests/test_git20_routing_nan_cost_cycle501_1215.py
- tests/test_git39_routing_huge_int_coercion_cycle495.py
- tests/test_review_8_14.py
- tests/test_sl_kit_k3_state_admission.py
- tests/test_exam_c10_weak_model_route.py
- tests/retired_modules.txt
- docs/howto/queue.md
CHECK: `python -m pytest -q`
