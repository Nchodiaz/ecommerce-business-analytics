# E-commerce Business Analytics

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![DuckDB](https://img.shields.io/badge/DuckDB-SQL-FFF000?logo=duckdb&logoColor=black)](https://duckdb.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)

An end-to-end analytics case study that turns **541,909 raw transaction lines** into an
auditable star schema, commercial KPIs, customer segments, retention cohorts, an interactive
dashboard, and a recruiter-friendly Excel report.

[Excel report](reports/ecommerce-business-analytics.xlsx) · [Customer segments](assets/customers.png) · [Retention by cohort](assets/cohorts.png)

![Streamlit sales overview](assets/dashboard.png)

## Executive summary

The analysis covers a UK-based online retailer from December 2010 to December 2011. Positive
sales are deliberately separated from cancellations and returns, while customer-level metrics
exclude anonymous transactions only where identity is required.

| KPI | Result |
|---|---:|
| Sales revenue | **£10.67M** |
| Orders | **19,960** |
| Known customers | **4,338** |
| Average order value | **£534.40** |
| Units sold | **5.59M** |
| Return value / sales | **8.4%** |

## Business findings

1. **Plan for more orders before Christmas.** November 2011 sales rose 30.7% from October,
   reaching £1.51M. Orders increased from 2,040 to 2,769 (+35.7%) while the average basket
   fell from £566.17 to £545.14 (−3.7%). Use order volume to plan fulfilment capacity and
   test complementary product suggestions to lift basket value.
2. **Test a follow-up after the first observed purchase.** Of 3,974 customers with a full
   next calendar month, 940 bought again (23.7%). Compare a reminder against a control
   group using next-month repurchase as the outcome. November's cohort lacks a complete
   December follow-up and is excluded from that calculation.
3. **A valuable group is at risk.** The RFM model identifies 662 at-risk customers representing
   £0.83M in historical sales. This is a focused win-back audience rather than a generic discount
   list.
4. **International scale and order economics differ.** The Netherlands and EIRE lead
   international revenue, while the Netherlands and Australia show unusually high order values.
   These markets merit a separate profitability review that includes shipping costs.
5. **The product ranking needs business rules.** Postage, fees and accounting adjustments are
   excluded from merchandise rankings, preventing operational codes from appearing as “top
   products.”

## Reading the cohort chart

![Monthly repurchase rates by observed cohort](assets/cohorts.png)

A blank cell means follow-up is incomplete. Zero means no customer returned that month.
Each customer's first recorded order defines their cohort. Customers may have bought
before the dataset starts. Excluding the initial December 2010 cohort as a sensitivity
check gives 616 of 3,089 customers (19.9%) for the next-month rate.

## Questions answered

- How are revenue, orders, active customers and order value changing over time?
- Which markets combine scale, customer reach and high-value baskets?
- Which merchandise products generate the most revenue and repeat demand?
- Which customer groups are champions, loyal, promising, at risk or hibernating?
- How quickly do acquisition cohorts return in subsequent months?
- How material are cancellations and returns relative to positive sales?

## Data model

```mermaid
flowchart LR
    U[UCI Excel source] --> P[Python validation and cleaning]
    P --> R[(raw_transactions)]
    R --> F[(fact_transactions)]
    R --> DC[dim_customer]
    R --> DP[dim_product]
    R --> DD[dim_date]
    R --> DG[dim_country]
    F --> M[SQL business marts]
    DC --> M
    DP --> M
    DD --> M
    DG --> M
    M --> S[Streamlit dashboard]
    M --> X[Excel executive report]
```

The SQL layer includes a line-level fact table, four conformed dimensions and marts for monthly
performance, countries, products, RFM segments, cohorts and data-quality reconciliation.

## Repository guide

```text
.
├── app.py                         # Interactive Streamlit dashboard
├── src/
│   ├── pipeline.py                # Download, validation, model build and exports
│   ├── insights.py                # Reproduce headline findings
│   └── workbook_payload.py        # Typed inputs for the Excel deliverable
├── sql/
│   ├── 01_star_schema.sql         # Fact and dimensions
│   ├── 02_business_marts.sql      # KPIs, RFM and cohorts
│   └── 03_interview_queries.sql   # Five reusable analytical questions
├── tests/test_pipeline.py         # Transformation tests
├── reports/ecommerce-business-analytics.xlsx
└── DATA_DICTIONARY.md
```

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m src.pipeline
python -m src.insights
pytest -q
streamlit run app.py
```

The pipeline downloads the official workbook automatically and creates a local DuckDB database
plus analysis-ready CSV exports. Raw and processed transaction data are intentionally excluded
from Git.

If you only want to review the finished analysis, download the
[Excel executive report](reports/ecommerce-business-analytics.xlsx). Use the country selector on **Market explorer** to compare any of the top 16 markets with the overall average order value.

## Quality controls

- 541,909 source rows reconcile to 541,909 modeled fact rows.
- Zero orphan customer keys and zero orphan product keys.
- Sales require positive quantity, positive price and a non-cancelled invoice.
- Returns and cancellations remain visible as a separate value measure.
- RFM scores use deterministic tie-breaking, so repeated runs produce the same segments.
- Unit tests cover header normalization, sales, returns, zero repeat purchases and incomplete follow-up.

## Limitations

- The source does not include product cost, shipping cost or marketing spend, so this project
  measures sales rather than profit or campaign ROI.
- Customer IDs are missing on 135,080 rows. Those rows remain in commercial totals but cannot be
  included in customer segmentation or cohorts.
- The source runs from 1 December 2010 to 9 December 2011. Totals include all rows. Monthly
  comparisons use only months fully inside those dates and assume continuous source coverage.
- RFM segments are analytical heuristics and should be validated through controlled campaigns.

## Data source

Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository.
[https://doi.org/10.24432/C5BW33](https://doi.org/10.24432/C5BW33). Licensed CC BY 4.0.

## Author

**Ignacio Díaz Guidet** — Data Analyst · Python · SQL · Power BI

[LinkedIn](https://www.linkedin.com/in/nachodiazg/) · [GitHub](https://github.com/Nchodiaz)
