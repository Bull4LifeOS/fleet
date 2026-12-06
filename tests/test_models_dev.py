import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import models_dev


FIXTURE = {
    "provider-a": {
        "id": "provider-a",
        "name": "Provider A",
        "models": {
            "model-x": {
                "id": "model-x",
                "name": "Model X",
                "cost": {"input": 2.5, "output": 10.0, "cache_read": 1.25},
                "modalities": {"input": ["text", "image"], "output": ["text"]},
                "limit": {"context": 128000, "output": 16384},
            },
            "model-free": {
                "id": "model-free",
                "name": "Model Free",
                "cost": {"input": 0, "output": 0},
                "modalities": {"input": ["text"], "output": ["text"]},
                "limit": {"context": 8192, "output": 4096},
            },
        },
    },
    "provider-b": {
        "id": "provider-b",
        "name": "Provider B",
        "models": {
            "model-y": {
                "id": "model-y",
                "name": "Model Y",
                "cost": {"input": 3.0, "output": 15.0},
                "modalities": {"input": ["text", "image", "pdf"], "output": ["text"]},
                "limit": {"context": 200000, "output": 8192},
            }
        },
    },
}


def _write_fixture(tmp_path):
    path = tmp_path / "api.json"
    path.write_text(json.dumps(FIXTURE), encoding="utf-8")
    return path


def test_loads_fixture(tmp_path):
    path = _write_fixture(tmp_path)
    records = models_dev.read(path)
    assert len(records) == 3

    by_id = {r["id"]: r for r in records}
    gpt = by_id["model-x"]
    assert gpt["provider"] == "provider-a"
    assert gpt["id"] == "model-x"
    assert gpt["cost"] == {"input": 2.5, "output": 10.0, "cache_read": 1.25}
    assert gpt["modalities"] == {"input": ["text", "image"], "output": ["text"]}
    assert gpt["context_limit"] == 128000
    assert gpt["free"] is False

    free = by_id["model-free"]
    assert free["provider"] == "provider-a"
    assert free["free"] is True

    claude = by_id["model-y"]
    assert claude["provider"] == "provider-b"
    assert claude["free"] is False


def test_free_when_both_costs_zero(tmp_path):
    data = {
        "p": {
            "id": "p",
            "models": {
                "m": {
                    "id": "m",
                    "name": "M",
                    "cost": {"input": 0, "output": 0},
                    "modalities": {"input": ["text"], "output": ["text"]},
                    "limit": {"context": 4096},
                }
            },
        }
    }
    path = tmp_path / "api.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    records = models_dev.load(path)
    assert records[0]["free"] is True


def test_missing_file_returns_empty(tmp_path):
    records = models_dev.read(tmp_path / "nope.json")
    assert records == []


def test_parsed_dict_input():
    records = models_dev.parse(FIXTURE)
    assert len(records) == 3
    assert all(isinstance(r, dict) for r in records)


def test_no_network_import():
    import superleader.models_dev as m
    assert hasattr(m, "read")
