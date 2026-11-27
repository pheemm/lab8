"""Простой ETL-процесс для данных сотрудников."""
from pathlib import Path
import sqlite3

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT = PROJECT_DIR / "data" / "raw_data.csv"
DEFAULT_DB = PROJECT_DIR / "employees.db"
REFERENCE_YEAR = 2024


class ETLPipeline:
    def __init__(self):
        self.raw_data = None
        self.transformed_data = None

    def extract(self, file_path):
        print("Извлечение данных...")
        self.raw_data = pd.read_csv(file_path)
        return self.raw_data

    def transform(self):
        if self.raw_data is None:
            raise ValueError("Сначала необходимо извлечь данные")
        data = self.raw_data.copy()
        data["experience_years"] = REFERENCE_YEAR - pd.to_datetime(data["join_date"]).dt.year
        data["salary_category"] = data["salary"].apply(
            lambda salary: "Низкая" if salary < 50000 else "Средняя" if salary < 60000 else "Высокая"
        )
        data["name"] = data["name"].str.strip()
        self.transformed_data = data
        print(f"Преобразовано записей: {len(data)}")
        return data

    def load(self, db_path=DEFAULT_DB):
        if self.transformed_data is None:
            raise ValueError("Сначала необходимо преобразовать данные")
        with sqlite3.connect(db_path) as connection:
            self.transformed_data.to_sql("employees", connection, if_exists="replace", index=False)
        print(f"Данные загружены в {db_path}")

    def run_pipeline(self, input_file=DEFAULT_INPUT, db_path=DEFAULT_DB):
        self.extract(input_file)
        self.transform()
        self.load(db_path)
        return self.transformed_data


if __name__ == "__main__":
    ETLPipeline().run_pipeline()
    print("ETL-процесс завершён")
