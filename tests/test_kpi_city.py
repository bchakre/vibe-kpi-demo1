import sqlite3
import sys
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR / "src"))

from src.kpi_city import city_kpi, DB_PATH


def create_test_db(path: Path) -> None:
    conn = sqlite3.connect(path)
    with conn:
        conn.execute(
            """
            CREATE TABLE customers_raw (
                customer_id INTEGER PRIMARY KEY,
                city TEXT,
                monthly_spend REAL,
                churned INTEGER
            )
            """
        )
        conn.executemany(
            "INSERT INTO customers_raw (customer_id, city, monthly_spend, churned) VALUES (?, ?, ?, ?)",
            [
                (1, "Mumbai", 120.0, 0),
                (2, "Mumbai", 80.0, 1),
                (3, "Delhi", 150.0, 0),
            ],
        )
    conn.close()


def test_city_kpi_happy_path(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp_dir:
        db_path = Path(tmp_dir) / "test.db"
        create_test_db(db_path)
        monkeypatch.setattr('src.kpi_city.DB_PATH', db_path)

        result = city_kpi("Mumbai")

        assert result["city"] == "Mumbai"
        assert result["n_customers"] == 2
        assert result["avg_spend"] == 100.0
        assert result["churn_rate"] == 0.5


def test_city_kpi_rejects_sql_injection(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp_dir:
        db_path = Path(tmp_dir) / "test.db"
        create_test_db(db_path)
        monkeypatch.setattr('src.kpi_city.DB_PATH', db_path)

        result = city_kpi("Mumbai' OR 1=1 --")

        assert result is None
