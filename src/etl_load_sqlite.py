import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_CSV = BASE_DIR / "data" / "raw" / "customers_raw.csv"
DB_PATH = BASE_DIR / "data" / "db" / "analytics.db"

CREATE_CUSTOMERS_TABLE = """
CREATE TABLE IF NOT EXISTS customers_raw (
    customer_id INTEGER PRIMARY KEY,
    city TEXT,
    monthly_spend REAL,
    churned INTEGER
);
"""


def load_raw_data() -> pd.DataFrame:
    return pd.read_csv(RAW_CSV)


def create_database() -> None:
    conn = sqlite3.connect(DB_PATH)
    with conn:
        conn.execute(CREATE_CUSTOMERS_TABLE)
    conn.close()


def write_customers(df: pd.DataFrame) -> None:
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("customers_raw", conn, if_exists="replace", index=False)
    conn.close()


def main() -> None:
    create_database()
    df = load_raw_data()
    write_customers(df)
    print(f"Loaded {len(df)} rows into {DB_PATH}")


if __name__ == "__main__":
    main()
