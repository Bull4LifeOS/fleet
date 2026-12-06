"""study/worker.py: its selftest runs in the suite (no network, no git remote)"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_study_worker_selftest():
    r = subprocess.run([sys.executable, os.path.join(HERE, 'study', 'worker.py'), '--selftest'], capture_output=True, text=True,
                       timeout=60)
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'selftest: 10 of 10' in r.stdout
