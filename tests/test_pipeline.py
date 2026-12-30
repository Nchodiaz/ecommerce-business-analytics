import pandas as pd

from src.pipeline import clean_source, snake_case


def test_snake_case_source_headers() -> None:
    assert snake_case("InvoiceNo") == "invoice_no"
    assert snake_case("UnitPrice") == "unit_price"


def test_clean_source_separates_sales_and_returns() -> None:
    source = pd.DataFrame(
        {
            "InvoiceNo": ["100", "C101"],
            "StockCode": ["A", "A"],
            "Description": [" Product ", "Product"],
            "Quantity": [2, -1],
            "InvoiceDate": ["2024-01-01", "2024-01-02"],
            "UnitPrice": [10.0, 10.0],
            "CustomerID": [1, 1],
            "Country": ["United Kingdom", "United Kingdom"],
        }
    )

    result = clean_source(source)

    assert result["is_sale"].tolist() == [True, False]
    assert result["is_return"].tolist() == [False, True]
    assert result["sales_revenue"].tolist() == [20.0, 0.0]
    assert result["return_value"].tolist() == [0.0, 10.0]
    assert result.loc[0, "description"] == "Product"



def test_complete_follow_up_keeps_zero_activity_and_excludes_partial_months():
    from pathlib import Path

    import duckdb

    from src.pipeline import read_queries

    # A and B buy in January. Only C buys in February. March ends on the 9th.
    rows = pd.DataFrame({
        "InvoiceNo": ["1", "2", "3", "4", "5"],
        "StockCode": ["123"] * 5,
        "Description": ["Item"] * 5,
        "Quantity": [1] * 5,
        "InvoiceDate": ["2024-01-01", "2024-01-11", "2024-02-02", "2024-02-29", "2024-03-09"],
        "UnitPrice": [10.0] * 5,
        "CustomerID": [1, 2, 3, 3, 3],
        "Country": ["United Kingdom"] * 5,
    })
    with duckdb.connect() as db:
        db.register("raw_transactions", clean_source(rows))
        db.execute(read_queries(Path(__file__).resolve().parents[1]))
        follow_up = db.sql("""
            SELECT active_customers, cohort_size, retention_rate
            FROM cohort_retention WHERE cohort_index = 1
        """).fetchall()
        assert follow_up == [(0, 2, 0.0)]
        complete = db.sql("SELECT count(*) FROM monthly_performance WHERE is_complete")
        assert complete.fetchone() == (2,)
        assert db.sql("SELECT orders FROM kpi_summary").fetchone() == (5,)
