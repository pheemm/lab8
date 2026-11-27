import great_expectations as ge

from etl_pipeline import DEFAULT_INPUT, ETLPipeline


def test_data_quality():
    pipeline = ETLPipeline()
    pipeline.extract(DEFAULT_INPUT)
    data = ge.from_pandas(pipeline.transform())
    assert data.expect_table_columns_to_match_ordered_list([
        "id", "name", "age", "salary", "department", "join_date",
        "experience_years", "salary_category",
    ]).success
    assert data.expect_column_values_to_be_unique("id").success
    for column in ("id", "name", "salary"):
        assert data.expect_column_values_to_not_be_null(column).success
    assert data.expect_column_values_to_be_between("age", 18, 70).success
    assert data.expect_column_values_to_be_between("salary", 10000, 200000).success
    assert data.expect_column_values_to_be_in_set("department", ["IT", "HR", "Finance"]).success
