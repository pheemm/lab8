from time import perf_counter

from etl_pipeline import DEFAULT_INPUT, ETLPipeline


def test_performance(tmp_path):
    start = perf_counter()
    result = ETLPipeline().run_pipeline(DEFAULT_INPUT, tmp_path / "employees.db")
    elapsed = perf_counter() - start
    print(f"Время выполнения ETL: {elapsed:.3f} с")
    assert elapsed < 5
    assert len(result) == 7


def test_memory_usage(tmp_path):
    result = ETLPipeline().run_pipeline(DEFAULT_INPUT, tmp_path / "employees.db")
    memory = result.memory_usage(deep=True).sum()
    print(f"Размер данных в памяти: {memory} байт")
    assert memory < 10000
