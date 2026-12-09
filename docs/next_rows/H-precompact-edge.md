# H-precompact-edge: harden precompact inputs

## INTENT
Add tests-only hardening for superleader/precompact.py that pins how render and write treat missing files, empty inputs, malformed rows and Windows-style paths, so a lead's handoff writer never crashes on hostile repository data. Standard library only.

## OPEN ROWS
superleader/precompact.py has tests/test_precompact.py but no edge test file; Windows paths and malformed inputs are untested. This row changes no source file.

## DONE WHEN
- tests/test_precompact_edge.py passes
- precompact handles missing files and bad input without raising
- `python3 -m pytest -q tests/test_precompact_edge.py` passes

## FILES
- tests/test_precompact_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_precompact_edge.py`