# Banking Transactions Intelligence System — Architecture

## 1. Project Overview

The **Banking Transactions Intelligence System** is a Big Data analytics platform built using **PySpark** and **Spark SQL**. It processes large-scale banking transaction records and customer data to deliver fraud detection, customer intelligence, and business-ready analytics.

This system is designed as a modular, end-to-end pipeline that ingests raw CSV data, cleans and validates records, engineers meaningful features, runs analytical queries, detects fraudulent transactions using rule-based logic, segments customers by behavior, and produces output tables ready for dashboards and reporting.

---

## 2. System Goal

- **Ingest** raw customers and transactions data from CSV files.
- **Inspect** schemas, data quality, null counts, and duplicate counts.
- **Clean** and validate records (handle nulls, duplicates, invalid values).
- **Engineer features** such as transaction frequency, average amounts, risk indicators, and behavioral flags.
- **Run Spark SQL analytics** including aggregations, groupings, window functions, and time-series analysis.
- **Detect fraud** using rule-based logic and risk scoring.
- **Segment customers** based on transaction behavior and risk profiles.
- **Generate outputs** including analytics tables, fraud reports, customer segments, and dashboard-ready files.

---

## 3. Dataset Files

### `data/customers.csv`
Contains customer records. The exact schema and columns will be discovered dynamically during the data ingestion phase.

### `data/transactions.csv`
Contains banking transaction records. The exact schema and columns will be discovered dynamically during the data ingestion phase.

> **Note:** Column names, data types, and value distributions will be inspected programmatically. No assumptions are hardcoded.

---

## 4. High-Level Architecture

```mermaid
flowchart TD
    A[Customers CSV] --> B[Data Ingestion Layer]
    C[Transactions CSV] --> B
    B --> D[Data Inspection Layer]
    D --> E[Data Cleaning Layer]
    E --> F[Feature Engineering Layer]
    F --> G[Spark SQL Analytics Layer]
    F --> H[Fraud Detection Rules Engine]
    F --> I[Customer Intelligence Layer]
    G --> J[Analytics Output Tables]
    H --> K[Fraud Report and Risk Scores]
    I --> L[Customer Segments]
    J --> M[Reports and Dashboard Layer]
    K --> M
    L --> M
    M --> N[Business Insights and Recommendations]
```

---

## 5. Data Layers

```mermaid
flowchart LR
    A[Raw CSV Files: customers.csv and transactions.csv] --> B[Processed Cleaned Data]
    B --> C[Output Reports and Dashboard Tables]
```

| Layer | Description |
|-------|-------------|
| **Raw Layer** | Original CSV files stored in `data/` |
| **Processed Layer** | Cleaned and validated data stored in `data/processed/` |
| **Output Layer** | Final analytics tables, reports, and dashboard files in `data/output/` |

---

## 6. End-to-End Pipeline

```mermaid
flowchart TD
    S[Start Spark Session] --> L[Load Customers and Transactions CSV Files]
    L --> Q[Inspect Schemas and Data Quality]
    Q --> C[Clean Customers and Transactions]
    C --> T[Create Transaction and Customer Features]
    T --> V[Register Spark SQL Views]
    V --> SQL[Run Spark SQL Analytics Queries]
    T --> FR[Apply Fraud Detection Rules]
    FR --> RS[Calculate Risk Score and Risk Level]
    T --> CS[Generate Customer Segments]
    SQL --> O[Save Analytics Output Tables]
    RS --> O
    CS --> O
    O --> D[Dashboard or Final Reports]
    D --> X[Stop Spark Session]
```

---

## 7. Folder Structure

```
banking-transactions-intelligence-system/
│
├── data/
│   ├── customers.csv              # Raw customer data
│   ├── transactions.csv           # Raw transaction data
│   ├── processed/                 # Cleaned and validated data
│   │   └── .gitkeep
│   └── output/                    # Final output tables and reports
│       └── .gitkeep
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_spark_sql_analytics.ipynb
│   ├── 04_fraud_detection_rules.ipynb
│   ├── 05_customer_intelligence.ipynb
│   └── 06_final_dashboard.ipynb
│
├── src/
│   ├── __init__.py
│   ├── config.py                  # Path constants and configuration
│   ├── spark_session.py           # Spark session factory
│   │
│   ├── ingestion/
│   │   ├── __init__.py
│   │   └── load_data.py           # CSV loading and data inspection
│   │
│   ├── cleaning/
│   │   ├── __init__.py
│   │   └── clean_data.py          # Data cleaning and validation
│   │
│   ├── transformation/
│   │   ├── __init__.py
│   │   └── feature_engineering.py # Feature engineering pipeline
│   │
│   ├── analytics/
│   │   ├── __init__.py
│   │   └── sql_analytics.py       # Spark SQL analytics queries
│   │
│   ├── fraud_detection/
│   │   ├── __init__.py
│   │   └── fraud_rules_engine.py  # Rule-based fraud detection
│   │
│   ├── customer_intelligence/
│   │   ├── __init__.py
│   │   └── customer_segmentation.py  # Customer segmentation logic
│   │
│   └── reporting/
│       ├── __init__.py
│       └── generate_reports.py    # Report and output generation
│
├── sql/
│   ├── transaction_analytics.sql  # Transaction-level SQL queries
│   ├── customer_analytics.sql     # Customer-level SQL queries
│   ├── fraud_analytics.sql        # Fraud-focused SQL queries
│   └── time_series_analytics.sql  # Time-series SQL queries
│
├── dashboard/
│   ├── .gitkeep
│   └── app.py                     # Streamlit dashboard (future)
│
├── reports/
│   └── .gitkeep
│
├── ARCHITECTURE.md                # This file
├── README.md                      # Project README
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
└── main.py                        # Main pipeline entry point
```

---

## 8. Main Modules

| Module | File | Purpose |
|--------|------|---------|
| **Spark Session** | `src/spark_session.py` | Create and configure SparkSession for local development |
| **Config** | `src/config.py` | Centralized path constants and settings |
| **Data Ingestion** | `src/ingestion/load_data.py` | Load CSV files and inspect DataFrames |
| **Data Cleaning** | `src/cleaning/clean_data.py` | Handle nulls, duplicates, invalid values |
| **Feature Engineering** | `src/transformation/feature_engineering.py` | Create derived features for analytics |
| **SQL Analytics** | `src/analytics/sql_analytics.py` | Execute Spark SQL analytical queries |
| **Fraud Detection** | `src/fraud_detection/fraud_rules_engine.py` | Apply rule-based fraud detection and risk scoring |
| **Customer Intelligence** | `src/customer_intelligence/customer_segmentation.py` | Segment customers by behavior and risk |
| **Reporting** | `src/reporting/generate_reports.py` | Generate output tables and report files |
| **Main Pipeline** | `main.py` | Orchestrate the full end-to-end pipeline |

---

## 9. Customers and Transactions Relationship

The `customers.csv` and `transactions.csv` datasets are linked through the `customer_id` field.

```mermaid
erDiagram
    CUSTOMERS {
        int customer_id PK
    }
    TRANSACTIONS {
        int transaction_id PK
        int customer_id FK
        timestamp transaction_timestamp
        double amount
        string merchant_category
        int is_fraud
        int year
        int month
    }
    CUSTOMERS ||--o{ TRANSACTIONS : "has many"
```

> **Note:** The actual columns will be confirmed after running the data inspection step. The schema above reflects the expected relationship.

---

## 10. Fraud Detection Rules Engine Design

The fraud detection module will apply **rule-based logic** to flag suspicious transactions. Planned rules include:

| Rule | Description |
|------|-------------|
| **High Amount** | Transactions exceeding a defined threshold |
| **Unusual Category** | Transactions in uncommon merchant categories for a customer |
| **Frequency Spike** | Sudden increase in transaction frequency |
| **Time Anomaly** | Transactions at unusual hours or dates |
| **Duplicate Patterns** | Multiple identical transactions in a short window |

### Risk Score Calculation

Each transaction will receive a **risk score** (0–100) based on weighted rule evaluations:

```mermaid
flowchart TD
    T[Transaction Record] --> R1[Rule 1: High Amount Check]
    T --> R2[Rule 2: Category Anomaly Check]
    T --> R3[Rule 3: Frequency Spike Check]
    T --> R4[Rule 4: Time Anomaly Check]
    T --> R5[Rule 5: Duplicate Pattern Check]
    R1 --> W[Weighted Score Aggregation]
    R2 --> W
    R3 --> W
    R4 --> W
    R5 --> W
    W --> RS[Risk Score: 0 to 100]
    RS --> RL{Risk Level Classification}
    RL -->|0-30| LOW[Low Risk]
    RL -->|31-60| MEDIUM[Medium Risk]
    RL -->|61-100| HIGH[High Risk]
```

---

## 11. Customer Intelligence Design

The customer intelligence module will analyze customer behavior and segment customers into meaningful groups:

| Segment | Description |
|---------|-------------|
| **High-Value** | Customers with high total spending |
| **Frequent** | Customers with high transaction counts |
| **Dormant** | Customers with low or no recent activity |
| **At-Risk** | Customers with elevated fraud indicators |
| **New** | Recently onboarded customers |

```mermaid
flowchart TD
    CD[Customer Data + Transaction Features] --> A1[Total Spending Analysis]
    CD --> A2[Transaction Frequency Analysis]
    CD --> A3[Recency Analysis]
    CD --> A4[Fraud Flag Analysis]
    A1 --> SEG[Customer Segmentation Engine]
    A2 --> SEG
    A3 --> SEG
    A4 --> SEG
    SEG --> S1[High-Value Customers]
    SEG --> S2[Frequent Customers]
    SEG --> S3[Dormant Customers]
    SEG --> S4[At-Risk Customers]
    SEG --> S5[New Customers]
```

---

## 12. Output Tables

The system will generate the following output tables:

| Output Table | Description | Format |
|-------------|-------------|--------|
| `cleaned_customers` | Validated customer records | Parquet / CSV |
| `cleaned_transactions` | Validated transaction records | Parquet / CSV |
| `transaction_analytics` | Aggregated transaction metrics | Parquet / CSV |
| `customer_analytics` | Customer-level analytics | Parquet / CSV |
| `fraud_flagged_transactions` | Transactions flagged by fraud rules | Parquet / CSV |
| `risk_scored_transactions` | Transactions with risk scores | Parquet / CSV |
| `customer_segments` | Customer segmentation results | Parquet / CSV |
| `monthly_trends` | Monthly transaction trends | CSV |
| `category_summary` | Spending by merchant category | CSV |

---

## 13. Future Dashboard Design

A Streamlit-based dashboard is planned for a future phase. It will provide:

- **Overview Panel**: Total customers, total transactions, fraud rate
- **Transaction Analytics**: Charts for monthly trends, category breakdown
- **Fraud Monitor**: Real-time fraud flagging and risk score distribution
- **Customer Segments**: Interactive segment explorer
- **Drill-Down Views**: Click-through from summary to transaction detail

> **Note:** Dashboard implementation will begin after all analytics and fraud detection modules are complete and tested.

---

## 14. Step-by-Step Implementation Roadmap

| Phase | Description | Status |
|-------|-------------|--------|
| **Phase 1** | Project Architecture and Data Ingestion | 🔄 In Progress |
| **Phase 2** | Data Understanding and Exploration | ⬜ Pending |
| **Phase 3** | Data Cleaning and Validation | ⬜ Pending |
| **Phase 4** | Feature Engineering | ⬜ Pending |
| **Phase 5** | Spark SQL Analytics | ⬜ Pending |
| **Phase 6** | Fraud Detection Rules Engine | ⬜ Pending |
| **Phase 7** | Customer Intelligence and Segmentation | ⬜ Pending |
| **Phase 8** | Dashboard and Reporting | ⬜ Pending |

### Phase 1 Deliverables:
- [x] Project folder structure
- [x] ARCHITECTURE.md documentation
- [x] README.md
- [x] `src/spark_session.py` — SparkSession factory
- [x] `src/config.py` — Path constants
- [x] `src/ingestion/load_data.py` — CSV loading and DataFrame inspection
- [x] `main.py` — Initial pipeline (load + inspect)
- [x] `requirements.txt`
- [x] `.gitignore`

---

*Last Updated: May 2026*
*Phase: 1 — Architecture and Data Ingestion*
