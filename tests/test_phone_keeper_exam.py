"""the exam of phone_keeper: every task can be done, none passes by doing nothing, and the verdict is the one RULES.md names"""
import json
import shutil

import pytest

pytest.importorskip("fcntl")                      # the keeper lives on Linux and Android
from phone_keeper.exam import day as D             # noqa: E402
from phone_keeper.exam import run as R             # noqa: E402
from phone_keeper.exam.tasks import TASKS, put, said  # noqa: E402
from phone_keeper.settings import DEFAULTS, write_json  # noqa: E402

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


def test_a_page_that_fits_is_seen_however_it_was_repaired(tmp_path):
    t = next(t for t in TASKS if t["name"] == "page-too-wide")
    page = t["files"]["page.html"].replace("min-width: 48rem; ", "")
    for css, fits in (("width: 720px; max-width: 100%;", True), ("max-width: 720px;", True), ("max-width: 100%; min-width: 720px;", False), ("width: 720px;", False)):
        put(str(tmp_path), {"page.html": page.replace("width: 720px;", css)})
        assert t["check"](str(tmp_path), "")[0] is fits, css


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
    cut = [r for r in got if (r["task"], r["arm"], r["round"]) != (TASKS[0]["name"], "new", 2)]
    assert "**8 of 19** |" in R.table(cut)                                   # a task whose rounds are not all there is not counted


def test_a_day_is_fed_checked_and_counted(tmp_path, monkeypatch):
    now = [1000.0]
    conf = dict(DEFAULTS, base=str(tmp_path))
    box, runs = tmp_path / "inbox", tmp_path / "runs"

    def sleep(s):                                  # a keeper that knows every answer, but is dead in the third task
        now[0] += s
        for f in list(box.glob("*.json")) if box.exists() else []:
            doc = json.loads(f.read_text())
            f.unlink()
            n = int(doc["id"].split("-")[-1])
            if n != 2:
                write_json(str(runs / doc["id"] / "result.json"), {
                    "ok": True, "end": "done", "answer": TASKS[n % 20]["solve"](doc["cwd"]) if n else "ANSWER: wrong", "work_s": 30.0, "rest_s": 10.0,
                    "wait_s": 0.0, "peak_mb": 100.0, "max_c": 39.0, "before": {"level": 80}, "after": {"level": 79 - n}, "tokens": 5})
        with open(tmp_path / "beats.jsonl", "a") as fh:
            for at in range(int(now[0] - s), int(now[0]), 60):
                if not 1200 < at < 1900:
                    fh.write(json.dumps({"at": at, "pid": 1 if at < 1900 else 2}) + "\n")
    D.feed(conf, 1, 0.01, 600, clock=lambda: now[0], sleep=sleep, wait_s=700)
    got = D.lines(str(tmp_path / "exam" / "day.jsonl"))
    assert [r["ok"] for r in got][:4] == [False, True, False, True] and got[2]["end"] == "never answered"
    assert got[0]["packed"] and not got[-1]["packed"] and now[0] >= 1000 + 3600
    text = D.table(str(tmp_path))
    assert "2 keeper(s), 1 gaps over 3 minutes" in text and "never answered: 1" in text and "work share 75 %" in text


def test_an_agent_that_looks_into_the_exam_is_seen(tmp_path):
    f = tmp_path / "events.jsonl"
    f.write_text('{"type": "tool_execution_start", "args": {"command": "ls ~"}}\n')
    assert not R.peeked(str(tmp_path))
    f.write_text('{"type": "tool_execution_start", "args": {"command": "cat ../../repo/phone_keeper/exam/tasks.py"}}\n')
    assert R.peeked(str(tmp_path))
