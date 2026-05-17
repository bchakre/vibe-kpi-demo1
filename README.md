# Vibe KPI Demo 1

Install requirements:

```bash
pip install -r requirements.txt
```

Run ETL:

```bash
python src/etl_load_sqlite.py
```

Run KPI script:

```bash
python src/kpi_city.py
```

Run tests:

```bash
pytest
```

Files:

- `data/raw/customers_raw.csv` - sample source data for customers and churn.
- `data/db/analytics.db` - SQLite analytics database file.
- `src/etl_load_sqlite.py` - ETL script that loads the sample CSV into SQLite.
- `src/kpi_city.py` - city KPI script using parameterized SQL to avoid injection.
- `tests/test_kpi_city.py` - pytest cases for a normal query and injection attempt.
