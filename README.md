# PesaPap Capstone Project
# PesaPap: Digital Payments Growth, Customer Behaviour and Retention Analytics

## Project Overview

PesaPap is an end-to-end fintech data analytics capstone project focused on understanding digital payment activity, customer behaviour, acquisition performance and retention.

The project analyses synthetic mobile money data to identify patterns that can help business stakeholders make informed decisions about customer acquisition, product engagement and customer retention.

**Track:** B – Fintech / Mobile Money  
**Author:** Opolot Nelson  
**Repository:** [PesaPap Capstone on GitHub](https://github.com/OpolotNelson/plp-capstone-b-opolot-nelson)

## Business Problem

Digital payment businesses need to understand which acquisition channels attract valuable customers, which locations and products generate transaction activity, and how customer engagement changes over time.

This project addresses the following business questions:

1. Which acquisition channels attract the most customers?
2. Which counties and payment products generate the highest transaction activity and value?
3. How do transaction volume and value change over time?
4. Which customer segments are most valuable or at risk of becoming inactive?
5. How does customer retention change across monthly signup cohorts?
6. Is there a statistically significant difference in conversion rates between the experiment groups?

## Project Objectives

- Generate and analyse a realistic synthetic fintech dataset.
- Audit and clean customer, transaction and experiment records.
- Explore customer acquisition, transaction activity and product performance.
- Segment customers using RFM analysis.
- Measure monthly cohort retention.
- Use SQL to calculate business performance metrics.
- Evaluate experiment conversion rates using statistical testing.
- Produce reports and visualisations to support business decisions.

## Dataset

The project uses custom-generated synthetic data created with Python.

The datasets represent:
- Customer registration and acquisition information.
- Mobile money transactions.
- Experiment group assignments and conversion outcomes.

The data is synthetic and does not represent real customers or actual financial transactions. Customer identifiers are pseudonymous. No real names, phone numbers, account numbers, PINs or private financial records are used.

See `data/README.md` for further information about data generation and privacy.

## Tools and Technologies

- **Python:** data processing and analysis.
- **Pandas and NumPy:** data cleaning and manipulation.
- **Matplotlib and Seaborn:** data visualisation.
- **SQLite:** relational data storage and SQL analysis.
- **SciPy:** statistical hypothesis testing.
- **Google Colab:** notebook development and execution.
- **GitHub:** project version control and documentation.
- **Microsoft Excel:** stakeholder reporting.

## Repository Structure

plp-capstone-b-opolot-nelson/
│
├── README.md
├── requirements.txt
│
├── data/
│   ├── README.md
│   ├── generate_data.py
│   ├── customers_raw.csv
│   ├── transactions_raw.csv
│   ├── experiments_raw.csv
│   └── cleaned/
│       ├── customers.csv
│       ├── transactions.csv
│       └── experiments.csv
│
├── src/
│   ├── README.md
│   └── cleaning.py
│
├── notebooks/
│   ├── README.md
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
│
├── sql/
│   ├── README.md
│   └── queries.sql
│
└── reports/
    ├── README.md
    ├── data_quality_audit.csv
    ├── cleaning_log.csv
    ├── data_quality_comparison.csv
    ├── eda_customers_by_county.csv
    ├── eda_customers_by_channel.csv
    ├── eda_product_analysis.csv
    ├── eda_county_performance.csv
    ├── eda_channel_performance.csv
    ├── eda_monthly_trends.csv
    ├── rfm_customer_segments.csv
    ├── rfm_segment_summary.csv
    ├── cohort_retention.csv
    ├── eda_experiment_summary.csv
    ├── eda_kpis.csv
    ├── kpi_scorecard.csv
    ├── sql_acquisition_performance.csv
    ├── sql_county_performance.csv
    ├── sql_product_performance.csv
    ├── sql_monthly_trends.csv
    ├── sql_high_value_customers.csv
    ├── sql_channel_value.csv
    ├── sql_county_rankings.csv
    ├── sql_customer_frequency.csv
    ├── experiment_conversion_results.csv
    ├── stakeholder_summary.xlsx
    ├── executive_findings.txt
    ├── executive_summary.pdf
    ├── visual_report.pdf
    ├── slides.pdf
    │
    └── figures/
        ├── customers_by_county.png
        ├── customers_by_channel.png
        ├── transaction_amount_distribution.png
        ├── transaction_value_by_product.png
        ├── transaction_value_by_county.png
        ├── transaction_value_by_channel.png
        ├── monthly_transaction_trend.png
        ├── rfm_customer_segments.png
        ├── cohort_retention_heatmap.png
        ├── experiment_conversion_rates.png
        ├── monthly_transaction_value_analysis.png
        ├── acquisition_channel_value_analysis.png
        ├── county_value_analysis.png
        ├── visual_county_performance.png
        ├── visual_product_performance.png
        ├── visual_monthly_trend.png
        ├── visual_channel_performance.png
        └── visual_experiment_conversion.png

    └── PesaPap_Capstone_Presentation.pptx

```

## Analysis Workflow

### 1. Data Cleaning and Quality Audit

Notebook: `notebooks/01_cleaning.ipynb`

- Generated the synthetic datasets.
- Examined missing values, duplicate records and invalid entries.
- Conducted a six-dimension data quality audit.
- Created reusable cleaning functions.
- Exported cleaned datasets and quality reports.
- Stored the cleaned data in CSV files and SQLite.

### 2. Exploratory Data Analysis

Notebook: `notebooks/02_eda.ipynb`

- Analysed customer distribution by county and acquisition channel.
- Examined transaction amounts and payment products.
- Compared county and acquisition channel performance.
- Analysed monthly transaction trends.
- Performed RFM customer segmentation.
- Calculated monthly cohort retention.
- Examined experiment conversion rates.

### 3. Business and SQL Analysis

Notebook: `notebooks/03_analysis.ipynb`

- Created SQL queries using filtering, aggregation and joins.
- Analysed customer acquisition and transaction performance.
- Compared product and county performance.
- Used `HAVING` and SQL window functions.
- Calculated business KPIs.
- Conducted a chi-square test to evaluate experiment conversion differences.
- Exported analysis tables and a stakeholder Excel report.


## Key Deliverables

- Three reproducible Jupyter notebooks covering data cleaning, exploratory analysis and business analysis.
- Synthetic raw and cleaned datasets.
- Data quality audit and cleaning reports.
- SQL queries and business performance analysis.
- RFM customer segmentation and cohort retention analysis.
- KPI scorecard and statistical experiment evaluation.
- Excel stakeholder summary.
- Executive findings report.
- Executive summary PDF.
- Visual analytics report PDF and supporting charts.
- PowerPoint presentation (PPTX) and PDF version.

## Key Findings and Recommendations

The detailed findings are documented in `reports/executive_findings.txt` and the exported analysis tables in the `reports/` folder.

The analysis is intended to support decisions on:

- Improving customer acquisition investment.
- Strengthening engagement with high-value customers.
- Improving payment product adoption.
- Identifying customers who may require retention interventions.
- Using experiment results to guide product decisions.

## How to Run the Project

1. Download or clone this public repository.
2. Install the Python dependencies listed in `requirements.txt`.
3. Open the notebooks in the `notebooks/` directory using Jupyter Notebook or Google Colab.
4. Run the notebooks in numerical order:
   - `01_cleaning.ipynb`
   - `02_eda.ipynb`
   - `03_analysis.ipynb`

The notebooks use the cleaned datasets stored in the repository. The first notebook contains the data-generation and cleaning workflow.

## Ethics and Privacy

This project uses synthetic data for educational and analytical purposes only. It does not use real customer records or confidential financial information. Findings should be interpreted as demonstrations using simulated data and not as claims about an actual financial institution.

## Author

**Opolot Nelson**  
Data Analytics Capstone Project – Track B  
GitHub: [OpolotNelson](https://github.com/OpolotNelson)
