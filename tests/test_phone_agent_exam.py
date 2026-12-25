"""the exam of phone_agent: every task can be done, none passes by doing nothing, and the verdict is the one RULES.md names"""
import shutil

import pytest

pytest.importorskip("fcntl")                      # the keeper lives on Linux and Android
from phone_agent.exam import run as R             # noqa: E402
from phone_agent.exam.tasks import TASKS, put, said  # noqa: E402

BY_NAME = pytest.mark.parametrize("t", TASKS, ids=[t["name"] for t in TASKS])


def test_twenty_tasks_with_names_of_their_own():
    assert len(TASKS) == 20 == len({t["name"] for t in TASKS})


@BY_NAME
def test_doing_nothing_fails_and_the_known_answer_passes(t, tmp_path):
    if t["name"] == "fix-slug-js" and not shutil.which("node"):
        pytest.skip("no node here")
    put(str(tmp_path), t["files"])
    assert not t["check"](str(tmp_path), "I have done it. ANSWER: done")[0]
    answer = t["solve"](str(tmp_path))
    ok, why = t["check"](str(tmp_path), answer)
    assert ok, why


def test_an_answer_is_read_through_the_ornaments_of_a_chat():
    assert said("so:\nANSWER: 12\nno,\n**ANSWER:** `src/a.py`") == "src/a.py"
    assert said("twelve") is None


def test_a_pasted_answer_writes_files_and_never_outside_its_folder(tmp_path):
    d = tmp_path / "w"
    d.mkdir()
    put(str(d), {"a.txt": "old\n", "B C.txt": "x"})
    R.write_back(str(d), "sure\n=== FILE a.txt\n```\nnew\n```\n=== END\n=== FILE ../out.txt\nbad\n=== END\n=== MOVE B C.txt TO b/c.txt\n=== MOVE a.txt TO ../b\n=== REMOVE ../w\n")
    assert (d / "a.txt").read_text() == "new\n" and (d / "b" / "c.txt").read_text() == "x"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["w"]


def _row(task, arm, rnd, ok):
    return {"task": task, "arm": arm, "round": rnd, "ok": ok, "work_s": 10.0, "rest_s": 0.0, "wait_s": 5.0, "peak_mb": 100, "max_c": 38.0}


def test_the_verdict_needs_two_of_three_rounds_and_a_sign_test():
    got = []
    for i, t in enumerate(TASKS):
        for rnd in (1, 2, 3):
            got.append(_row(t["name"], "new", rnd, i < 9 and rnd != 2))          # 9 tasks, two of three rounds
            got.append(_row(t["name"], "old", rnd, i < 4 or rnd == 1))           # 4 tasks; one lucky round is no pass
            got.append(_row(t["name"], "pasted", rnd, i < 6))
    text = R.table(got)
    assert "**9 of 20** |" in text and "**4 of 20**" in text
    assert "only new passed 5, only old passed 0, p = 0.0312: better" in text
    assert "only new passed 3, only pasted passed 0, p = 0.1250: not shown better" in text


def test_an_agent_that_looks_into_the_exam_is_seen(tmp_path):
    f = tmp_path / "events.jsonl"
    f.write_text('{"type": "tool_execution_start", "args": {"command": "ls ~"}}\n')
    assert not R.peeked(str(tmp_path))
    f.write_text('{"type": "tool_execution_start", "args": {"command": "cat ../../repo/phone_agent/exam/tasks.py"}}\n')
    assert R.peeked(str(tmp_path))
