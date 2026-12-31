import duckdb
import pandas as pd
import pytest

from src.sql_agent import extract_sql, run_sql

DF = pd.DataFrame({"amount": [10, 20]})


def test_select_works():
    assert run_sql(DF, "SELECT sum(amount) AS total FROM data")["total"][0] == 30


def test_extracts_fenced_sql():
    assert extract_sql("```sql\nSELECT 1\n```") == "SELECT 1"


@pytest.mark.parametrize("sql", ["DROP TABLE data", "SELECT 1; SELECT 2", "COPY data TO 'x.csv'"])
def test_blocks_unsafe_sql(sql):
    with pytest.raises(ValueError):
        run_sql(DF, sql)


def test_blocks_file_reads():
    with pytest.raises(duckdb.Error):
        run_sql(DF, "SELECT * FROM read_csv('/etc/passwd')")
