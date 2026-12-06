"""Tests for superleader.board_transfer: moving rows between board backends.

The SQLite tests seed a real temp board, export it to a nested path, and import
it into a second temp board. The GitHub test uses a fake transport (never the
network) and checks the create and comment POST bodies it receives.
"""

import json

import pytest

from superleader import board_transfer, github_board, sqlite_board


def _note_texts(row):
    """Pull note texts out of a row, whatever shape the backend stored them in."""
    texts = []
    for entry in row.get("notes") or []:
        if isinstance(entry, dict):
            texts.append(entry.get("text") or entry.get("note") or entry.get("body"))
        else:
            texts.append(str(entry))
    return texts


def test_sqlite_export_import_round_trip(tmp_path):
    source_path = tmp_path / "source.db"
    export_path = tmp_path / "backups" / "deep" / "board.json"

    with sqlite_board.SqliteBoard(str(source_path)) as source:
        first = source.create(
            title="write the guide",
            body="cover export and import",
            status="open",
            assignee="worker-1",
            score=8,
            cost=2,
        )
        second = source.create(
            title="fix the queue",
            body="rank by gain per cost",
            status="claimed",
            assignee="worker-2",
            score=5,
            cost=3,
        )
        source.note(first["id"], "started exploring")
        source.note(first["id"], "guide outline ready")
        source.note(second["id"], "claimed by worker-2")
        source_ids = [first["id"], second["id"]]

        count = board_transfer.export_rows(source, export_path)

    assert count == 2
    assert export_path.is_file()
    exported = json.loads(export_path.read_text(encoding="utf-8"))
    assert isinstance(exported, list)
    assert [row["title"] for row in exported] == ["write the guide", "fix the queue"]

    # Pre-seed the target with two rows so ids generated for the imported
    # rows cannot coincide with either source id.
    with sqlite_board.SqliteBoard(str(tmp_path / "target.db")) as target:
        target.create(title="already here")
        target.create(title="also already here")
        new_ids = board_transfer.import_rows(target, export_path)

        assert len(new_ids) == 2
        assert not any(new_id in source_ids for new_id in new_ids)
        imported = [target.row(new_id) for new_id in new_ids]
        # The returned ids are the target board's own ids for the new rows.
        assert [row["id"] for row in target.rows(status="open")][-1:] == [new_ids[0]]

    assert [row["title"] for row in imported] == ["write the guide", "fix the queue"]
    assert [row["body"] for row in imported] == [
        "cover export and import",
        "rank by gain per cost",
    ]
    assert [row["status"] for row in imported] == ["open", "claimed"]
    assert [row["assignee"] for row in imported] == ["worker-1", "worker-2"]
    assert [row["score"] for row in imported] == [8, 5]
    assert [row["cost"] for row in imported] == [2, 3]
    assert _note_texts(imported[0]) == ["started exploring", "guide outline ready"]
    assert _note_texts(imported[1]) == ["claimed by worker-2"]


def test_import_into_github_board_posts_creates_and_notes(tmp_path):
    payload_path = tmp_path / "rows.json"
    payload_path.write_text(
        json.dumps(
            [
                {
                    "title": "task one",
                    "body": "body one",
                    "status": "open",
                    "notes": ["note one"],
                },
                {
                    "title": "task two",
                    "body": "body two",
                    "status": "claimed",
                    "notes": [{"text": "note two"}],
                },
            ]
        ),
        encoding="utf-8",
    )

    calls = []
    next_number = [100]

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, body_bytes))
        body = json.loads(body_bytes) if body_bytes else {}
        if method == "POST" and url.endswith("/issues"):
            next_number[0] += 1
            return 201, json.dumps(
                {
                    "number": next_number[0],
                    "title": body.get("title"),
                    "body": body.get("body"),
                    "state": "open",
                    "labels": [{"name": label} for label in body.get("labels") or []],
                }
            ).encode("utf-8")
        if method == "POST" and url.endswith("/comments"):
            return 201, json.dumps({"id": 999, "body": body.get("body")}).encode("utf-8")
        return 404, b"{}"

    board = github_board.GithubBoard(
        "owner",
        "repo",
        "fake-token-for-test",
        transport=transport,
        base_url="https://api.github.com",
    )
    new_ids = board_transfer.import_rows(board, payload_path)

    assert new_ids == [101, 102]

    create_bodies = [
        json.loads(body)
        for method, url, body in calls
        if method == "POST" and url.endswith("/issues")
    ]
    assert [body["title"] for body in create_bodies] == ["task one", "task two"]
    assert [body["labels"] for body in create_bodies] == [["open"], ["claimed"]]
    assert [body["body"] for body in create_bodies] == ["body one", "body two"]

    comment_calls = [
        (url, json.loads(body))
        for method, url, body in calls
        if method == "POST" and url.endswith("/comments")
    ]
    assert comment_calls == [
        (
            "https://api.github.com/repos/owner/repo/issues/101/comments",
            {"body": "note one"},
        ),
        (
            "https://api.github.com/repos/owner/repo/issues/102/comments",
            {"body": "note two"},
        ),
    ]


def test_import_rejects_top_level_object(tmp_path):
    path = tmp_path / "object.json"
    path.write_text(json.dumps({"title": "not a list"}), encoding="utf-8")

    with sqlite_board.SqliteBoard(str(tmp_path / "board.db")) as board:
        with pytest.raises(ValueError):
            board_transfer.import_rows(board, path)
        assert board.rows() == []


def test_import_rejects_item_without_title(tmp_path):
    path = tmp_path / "no-title.json"
    path.write_text(
        json.dumps([{"title": "fine", "body": "ok"}, {"body": "missing title"}]),
        encoding="utf-8",
    )

    with sqlite_board.SqliteBoard(str(tmp_path / "board.db")) as board:
        with pytest.raises(ValueError):
            board_transfer.import_rows(board, path)
        # Validation happens before any row is created.
        assert board.rows() == []


def test_export_empty_board_and_import_empty_list(tmp_path):
    export_path = tmp_path / "nested" / "empty.json"

    with sqlite_board.SqliteBoard(str(tmp_path / "source.db")) as source:
        assert board_transfer.export_rows(source, export_path) == 0
    assert json.loads(export_path.read_text(encoding="utf-8")) == []

    with sqlite_board.SqliteBoard(str(tmp_path / "target.db")) as target:
        assert board_transfer.import_rows(target, export_path) == []
        assert target.rows() == []
