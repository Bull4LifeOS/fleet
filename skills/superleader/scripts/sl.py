"""Launcher: python <skill>/scripts/sl.py <verb> ... (puts scripts/ on sys.path)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from superleader.__main__ import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
