"""Entry point for ``python3 -m superleader``."""

import sys

from superleader.cli import main

try:
    raise SystemExit(main())
except SystemExit:
    raise
except Exception as exc:  # noqa: BLE001 - keep a traceback out of the user's terminal
    sys.stderr.write("error: %s\n" % exc)
    raise SystemExit(1)
