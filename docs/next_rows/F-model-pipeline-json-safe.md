INTENT: Add regression tests proving model_pipeline.assign output stays JSON-safe under non-finite scores and odd model ids.

OPEN: superleader/model_pipeline.py already promises JSON-safe assignments; the existing edge tests cover much of this but no dedicated regression file exists yet.

DONE WHEN:
- tests/test_model_pipeline_json_safe.py passes
- json.dumps(result, allow_nan=False) succeeds in every case

FILES: tests/test_model_pipeline_json_safe.py (new)

CHECK: python3 -m pytest tests/test_model_pipeline_json_safe.py -q