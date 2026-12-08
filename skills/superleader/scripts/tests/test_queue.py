from superleader import queue, __main__ as cli

def test_rank_json_ties_by_age():
    text = "\n".join([
        '{"id":"a","gain":10,"cost":5,"age":1}',
        '{"id":"b","gain":9,"cost":3,"age":2}',
        '{"id":"c","gain":6,"cost":3,"age":9}',
    ])
    assert [r["id"] for r in queue.rank(queue.parse(text))] == ["b", "c", "a"]

def test_rank_markdown_table():
    text = """| id | gain | cost | age |
|---|---|---|---|
| x | 4 | 4 | 1 |
| y | 8 | 2 | 1 |
"""
    assert [r["id"] for r in queue.rank(queue.parse(text))] == ["y", "x"]

def test_zero_cost_does_not_crash():
    rows = queue.parse('{"id":"z","gain":1,"cost":0}\n{"id":"w","gain":5,"cost":1}')
    assert queue.rank(rows)[0]["id"] == "z"

def test_cli(tmp_path, capsys):
    f = tmp_path / "r.jsonl"; f.write_text('{"id":"a","gain":1,"cost":1}\n{"id":"b","gain":3,"cost":1}')
    assert cli.main(["rank", str(f)]) == 0
    assert capsys.readouterr().out.splitlines()[0].split()[0] == "b"
    f.write_text("no rows here")
    assert cli.main(["rank", str(f)]) == 1
