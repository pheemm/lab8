import sqlite3

import pandas as pd
import pytest

from etl_pipeline import DEFAULT_INPUT, ETLPipeline


@pytest.fixture
def pipeline():
    return ETLPipeline()


def test_extract(pipeline):
    data = pipeline.extract(DEFAULT_INPUT)
    assert len(data) == 7
    assert list(data.columns) == ["id", "name", "age", "salary", "department", "join_date"]


def test_transform(pipeline):
    source = pipeline.extract(DEFAULT_INPUT)
    source.loc[0, "name"] = "  Иван Иванов  "
    data = pipeline.transform()
    assert data.loc[0, "name"] == "Иван Иванов"
    assert source.loc[0, "name"] == "  Иван Иванов  "
    assert data["experience_years"].tolist() == [4, 5, 6, 3, 9, 2, 4]
    assert data["salary_category"].tolist() == ["Средняя", "Высокая", "Средняя", "Средняя", "Высокая", "Низкая", "Средняя"]


def test_salary_boundaries(pipeline):
    pipeline.raw_data = pd.DataFrame({"name": [" A "] * 4, "join_date": ["2020-01-01"] * 4, "salary": [49999, 50000, 59999, 60000]})
    assert pipeline.transform()["salary_category"].tolist() == ["Низкая", "Средняя", "Средняя", "Высокая"]


def test_load(pipeline, tmp_path):
    db_path = tmp_path / "employees.db"
    expected = pipeline.run_pipeline(DEFAULT_INPUT, db_path)
    with sqlite3.connect(db_path) as connection:
        actual = pd.read_sql_query("SELECT * FROM employees ORDER BY id", connection)
    pd.testing.assert_frame_equal(actual, expected, check_dtype=False)


def test_data_quality(pipeline):
    pipeline.extract(DEFAULT_INPUT)
    data = pipeline.transform()
    assert data[["id", "name", "salary"]].notna().all().all()
    assert (data["salary"] > 0).all()
    assert data["age"].between(18, 70).all()


def test_stage_order(pipeline):
    with pytest.raises(ValueError):
        pipeline.transform()
    with pytest.raises(ValueError):
        pipeline.load()
