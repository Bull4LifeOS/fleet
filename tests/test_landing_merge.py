import subprocess
from pathlib import Path
import pytest
pytest.importorskip("superleader.landing_queue")
from superleader import landing_merge

def _git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)

def _init_repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t\u0040e.com")
    _git(repo, "config", "user.name", "t")
    (repo / "README.md").write_text("base\n")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-q", "-m", "base")
    return repo

def test_clean_merge(tmp_path):
    repo = _init_repo(tmp_path)
    _git(repo, "checkout", "-q", "-b", "row")
    (repo / "row.txt").write_text("row work\n")
    _git(repo, "add", "row.txt")
    _git(repo, "commit", "-q", "-m", "row")
    _git(repo, "checkout", "-q", "main")
    (repo / "main.txt").write_text("main work\n")
    _git(repo, "add", "main.txt")
    _git(repo, "commit", "-q", "-m", "main")
    _git(repo, "checkout", "-q", "row")
    res = landing_merge.merge(repo)
    assert (repo / "main.txt").exists()

def test_conflict_reporting(tmp_path):
    repo = _init_repo(tmp_path)
    _git(repo, "checkout", "-q", "-b", "row")
    (repo / "shared.txt").write_text("row version\n")
    _git(repo, "add", "shared.txt")
    _git(repo, "commit", "-q", "-m", "row")
    _git(repo, "checkout", "-q", "main")
    (repo / "shared.txt").write_text("main version\n")
    _git(repo, "add", "shared.txt")
    _git(repo, "commit", "-q", "-m", "main")
    _git(repo, "checkout", "-q", "row")
    res = landing_merge.merge(repo)
    assert "shared.txt" in list(res.conflicts)

def test_already_up_to_date(tmp_path):
    repo = _init_repo(tmp_path)
    _git(repo, "checkout", "-q", "-b", "row")
    res = landing_merge.merge(repo)
    assert res.up_to_date is True
