# INTENT
This row retires the `model_score.py`, `models_dev.py`, `notice.py`, `notice_batch.py`, `notice_config.py`, `notice_file.py`, `notice_log.py`, `notice_redact.py`, `notify.py`, `opencode_adapter.py`, and `outbox.py` modules. These are unused kit modules.

# OPEN ROWS
none

# DONE WHEN
1. Deleted the listed modules and their associated tests.
2. Removed all imports from `superleader/`.
3. Updated `tests/retired_modules.txt`.
4. All tests in `tests/` pass.

# FILES
- superleader/model_score.py
- superleader/models_dev.py
- superleader/notice.py
- superleader/notice_batch.py
- superleader/notice_config.py
- superleader/notice_file.py
- superleader/notice_log.py
- superleader/notice_redact.py
- superleader/notify.py
- superleader/opencode_adapter.py
- superleader/outbox.py
- tests/test_model_score.py
- tests/test_models_dev.py
- tests/test_notice.py
- tests/test_notice_batch.py
- tests/test_notice_config.py
- tests/test_notice_file.py
- tests/test_notice_log.py
- tests/test_notice_redact.py
- tests/test_notify.py
- tests/test_opencode_adapter.py
- tests/test_outbox.py
- tests/retired_modules.txt

# CHECK
python -m pytest -q tests/
