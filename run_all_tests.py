"""Запуск всех групп тестов с итоговым кодом завершения."""
import subprocess
import sys
from pathlib import Path


def run_all_tests():
    root = Path(__file__).resolve().parent
    test_files = ["tests/test_etl.py", "test_data_quality.py", "test_performance.py"]
    results = []
    for test_file in test_files:
        print(f"\nЗапуск {test_file}...", flush=True)
        result = subprocess.run([sys.executable, "-m", "pytest", test_file, "-v"], cwd=root)
        results.append(result.returncode == 0)
    print(f"\nИТОГ: {sum(results)}/{len(results)} групп тестов пройдено")
    return all(results)


if __name__ == "__main__":
    sys.exit(0 if run_all_tests() else 1)
