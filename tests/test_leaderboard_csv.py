import io

from superleader import leaderboard_csv, model_match


def test_wide_form_from_path(tmp_path):
    path = tmp_path / "leaderboard.csv"
    path.write_text(
        "model,coding,math\n"
        "alpha,90,80.5\n"
        "beta,85,82\n",
        encoding="utf-8",
    )

    expected = {
        "alpha": {"coding": 90, "math": 80.5},
        "beta": {"coding": 85, "math": 82},
    }
    assert leaderboard_csv.parse(path) == expected
    assert leaderboard_csv.parse(str(path)) == expected


def test_long_form_from_path(tmp_path):
    path = tmp_path / "leaderboard.csv"
    path.write_text(
        "model,task_kind,score\n"
        "alpha,coding,90\n"
        "alpha,math,80\n"
        "beta,coding,85\n",
        encoding="utf-8",
    )

    assert leaderboard_csv.parse(path) == {
        "alpha": {"coding": 90, "math": 80},
        "beta": {"coding": 85},
    }


def test_quoted_model_with_comma_and_bom_header(tmp_path):
    path = tmp_path / "leaderboard.csv"
    # utf-8-sig writes a BOM before the header; csv quoting keeps the
    # comma inside the model name in a single field.
    path.write_text(
        'model,coding,math\n"alpha, large",90,80\n',
        encoding="utf-8-sig",
    )

    expected = {"alpha, large": {"coding": 90, "math": 80}}
    assert leaderboard_csv.parse(path) == expected
    # A BOM at the start of CSV text is stripped the same way.
    assert leaderboard_csv.parse(
        '\ufeffmodel,coding,math\n"alpha, large",90,80\n'
    ) == expected


def test_blank_and_non_numeric_scores_are_skipped(tmp_path):
    path = tmp_path / "leaderboard.csv"
    path.write_text(
        "model,coding,math,chat\n"
        "alpha,90,,not-a-number\n"
        "beta,,82,\n",
        encoding="utf-8",
    )

    # None of these rows raise; blank and non-numeric cells are
    # simply absent from the mapping.
    assert leaderboard_csv.parse(path) == {
        "alpha": {"coding": 90},
        "beta": {"math": 82},
    }


def test_parse_accepts_csv_text_and_file_like():
    text = "model,coding,math\nalpha,90,80\n"
    expected = {"alpha": {"coding": 90, "math": 80}}

    assert leaderboard_csv.parse(text) == expected
    assert leaderboard_csv.parse(io.StringIO(text)) == expected


def test_mapping_feeds_model_match(tmp_path):
    path = tmp_path / "leaderboard.csv"
    path.write_text(
        "model,coding,math\n"
        "alpha,90,80\n"
        "beta,85,82\n",
        encoding="utf-8",
    )
    mapping = leaderboard_csv.parse(path)

    models = [{"id": "alpha", "name": "Alpha"}]
    out = model_match.match(models, mapping)

    assert len(out) == 1
    assert out[0]["scores"] == {"coding": 90, "math": 80}
    assert out[0]["scores"]["coding"] == 90
