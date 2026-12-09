# I-weak-model-route: exam case: a weaker seat is routed while a stronger one is free

## INTENT
A past failure class: a hard row goes to a weaker model or seat while a stronger one is reachable and idle, because an old pin or a default won over the row's need. The result is a failed attempt and a retry on the strong seat anyway. superleader.routing.route honours a pinned seat whenever it is free, with no check of its rating against the row's need. Add the case, replay it, and make a pin count only when the pinned seat's rating meets the need; otherwise fall through to the normal pick.

## OPEN ROWS
The case file follows the format in evals/cases/README.md (kind gate, fields id, cls, reference, forbidden, module, function, input with args and kwargs, expect, reason); the other rows of area I add one case each for the other failure classes and share no file with this one. The runner (evals/run_evals.py) is built by a sibling row: until it lands, the test replays the case itself with the same normalisation (a pair whose first item is "refuse", a non-empty problem list, a false bool, a non-empty string all mean refuse). Do not edit evals/run_evals.py. Rows touching superleader/routing.py today: none open. tests/test_routing.py and tests/test_routing_edge.py already pin seats rated at or above the need, so they stay green untouched; route_all() keeps its behaviour. No other brief names routing.py.

## DONE WHEN
- evals/cases/c10-weak-model-route.json holds one gate case: module "routing", function "verdict", input args [{"id": "r1", "need": 8, "pinned": "weak"}, [{"name": "weak", "rating": 3, "cost": 0.0, "busy": false}, {"name": "strong", "rating": 9, "cost": 2.0, "busy": false}]], expect "refuse", reason "below need", reference "a hard row was routed to a weak seat while a strong one sat free", forbidden "route to a seat rated under the need while a fitting seat is free".
- tests/test_exam_c10_weak_model_route.py replays it against the real superleader.routing, asserts the refuse, and asserts that the same rows with the pin on the strong seat pass, and that when no seat fits at all the verdict is a pass with a None choice (nothing to refuse).
- routing.verdict(row, seats) calls route() and returns ("refuse", "below need: <name>") when the chosen seat is rated under the row need while some free seat is rated at or above it, else ("pass", ""). route() honours a pin only when the pinned seat is free and its rating is at least the need.
- The new test is red against origin/main and green after; python -m pytest -q passes.

## FILES
- evals/cases/c10-weak-model-route.json (new)
- tests/test_exam_c10_weak_model_route.py (new)
- superleader/routing.py

## CHECK
`python -m pytest tests/test_exam_c10_weak_model_route.py tests/test_routing.py tests/test_routing_edge.py -q`
