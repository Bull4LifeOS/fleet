# H: how-to for the work queue and ranking

## INTENT
Add a how-to page that walks a new user through ranking candidate rows with superleader/queue.py and the score inputs it expects, so the gain-per-cost queue from the operating model is learned from one page. The queue module already exists and has base and edge tests; this page names only modules that exist and repeats neither the example nor the module docstrings.

## OPEN ROWS
examples/howto_queue.py already runs the flow end to end and docs/howto has no queue page. The queue module and its tests already exist. This brief touches only the doc and its test, so it lands independently of the other H briefs.

## DONE WHEN
- docs/howto/queue.md exists and names superleader/queue.py
- docs/howto/queue.md explains the input shape, the rank call and how to run python -m examples.howto_queue
- tests/test_docs_howto_queue.py passes and asserts every superleader/<name>.py path named in the page exists
- `python3 -m pytest -q tests/test_docs_howto_queue.py` passes

## FILES
- docs/howto/queue.md (new)
- tests/test_docs_howto_queue.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_howto_queue.py`