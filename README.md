# PesaPap: Digital Payments Growth, Customer Behaviour and Retention Analytics

**PLP Data Analytics Capstone Project | Track B – Fintech / Mobile Money**

**Author:** Opolot Nelson  
**Repository:** [plp-capstone-b-opolot-nelson](https://github.com/OpolotNelson/plp-capstone-b-opolot-nelson)

---

## 1. Project Overview

PesaPap is an end-to-end fintech data analytics project designed to examine digital payment activity, customer behaviour, acquisition performance and customer retention.

The project uses Python, SQL, statistical analysis and data visualisation to explore customer registration patterns, transaction performance, customer segments and experiment conversion rates.

The objective is to demonstrate how data analytics can transform raw data into meaningful business insights that support customer acquisition, product engagement and retention decisions.

**Important:** PesaPap is an educational project based on synthetic data. It does not represent a real financial institution or actual mobile money transactions.

## 2. Business Problem

Digital payment businesses need to understand how customers are acquired, how they use payment products, which locations generate the most activity and how customer engagement changes over time.

Without proper analysis, businesses may struggle to identify valuable customer segments, improve acquisition strategies and recognise customers who are at risk of becoming inactive.

This project addresses the following business questions:

1. Which acquisition channels attract the most customers and valuable users?
2. Which counties and payment products generate the highest transaction activity and value?
3. How do transaction volume and value change over time?
4. Which customer segments are valuable, loyal or potentially at risk?
5. How does customer retention change across monthly signup cohorts?
6. Is there a statistically significant difference in conversion rates between experiment groups?

## 3. Project Objectives

- Generate and analyse synthetic fintech datasets.
- Conduct data quality assessment and cleaning.
- Explore customer acquisition and transaction behaviour.
- Analyse transaction performance by county, product and channel.
- Perform Recency, Frequency and Monetary (RFM) customer segmentation.
- Measure customer retention using cohort analysis.
- Use SQL to calculate business performance indicators.
- Evaluate experiment conversion rates using statistical hypothesis testing.
- Develop visualisations, analytical reports and business recommendations.

## 4. Dataset Description

The project uses custom-generated synthetic data created with Python.

Three datasets are used:

| Dataset | Description |
|---|---|
| Customers | Customer registration, county and acquisition information. |
| Transactions | Simulated mobile money transaction records. |
| Experiments | Experiment group assignments and conversion outcomes. |

### Dataset size after cleaning

| Dataset | Records |
|---|---:|
| Customers | 10,000 |
| Transactions | 49,750 |
| Experiments | 9,940 |

The data generation process uses a fixed random seed to support reproducibility.

All transaction values are expressed in **dataset units**. No real-world currency is specified.

For further information about data generation and data privacy, see `data/README.md`.

## 5. Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| SQLite | Relational database storage |
| SQL | Business queries and KPI analysis |
| SciPy | Statistical hypothesis testing |
| Google Colab | Notebook development and execution |
| Microsoft Excel | Stakeholder reporting |
| GitHub | Version control and project documentation |

## 6. Repository Structure

The repository is organised as follows:

```text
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
    │
    ├── data_quality_audit.csv
    ├── cleaning_log.csv
    ├── data_quality_comparison.csv
    │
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
    │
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
    │
    ├── stakeholder_summary.xlsx
    ├── executive_findings.txt
    ├── executive_summary.pdf
    ├── visual_report.pdf
    ├── PesaPap_Capstone_Presentation.pptx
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
```

## 7. Analysis Workflow

The project is divided into three main analytical stages.

### 7.1 Data Cleaning and Quality Audit

**Notebook:** `notebooks/01_cleaning.ipynb`

Activities performed:

- Generated the synthetic customer, transaction and experiment datasets.
- Inspected dataset structure and data types.
- Examined missing values, duplicates and invalid records.
- Conducted a six-dimension data quality audit.
- Developed reusable data cleaning functions.
- Validated the cleaned datasets.
- Exported cleaned CSV files and data quality reports.
- Stored the cleaned datasets in SQLite.

### 7.2 Exploratory Data Analysis

**Notebook:** `notebooks/02_eda.ipynb`

Activities performed:

- Analysed customer distribution by county and acquisition channel.
- Examined transaction amounts and product performance.
- Compared transaction value across counties and acquisition channels.
- Analysed monthly transaction trends.
- Performed RFM customer segmentation.
- Calculated monthly customer cohort retention.
- Examined experiment conversion rates.
- Exported summary tables and visualisations.

### 7.3 Business and SQL Analysis

**Notebook:** `notebooks/03_analysis.ipynb`

Activities performed:

- Developed SQL queries for business analysis.
- Used filtering, aggregation and table joins.
- Applied `HAVING` for filtering aggregated results.
- Used SQL window functions for ranking.
- Analysed acquisition, county, product and monthly performance.
- Identified high-value customers and transaction frequency.
- Developed a KPI scorecard.
- Conducted a chi-square statistical test on experiment conversion rates.
- Exported analytical results and a stakeholder Excel workbook.

## 8. Key Findings

The analysis produced the following findings from the synthetic datasets.

### 8.1 Overall Performance

| KPI | Result |
|---|---:|
| Total customers | 10,000 |
| Total transactions | 49,750 |
| Total transaction value | 75,255,155.47 |
| Active customers | 9,936 |
| Customer activity rate | 99.36% |
| Average transaction value | 1,512.67 |
| Average transactions per active customer | 5.01 |

*Transaction values are in dataset units.*

### 8.2 Geographic Performance

Nairobi recorded the highest transaction value, at approximately **26.34 million dataset units**.

This identifies Nairobi as the leading county in the simulated transaction dataset.

### 8.3 Product Performance

Bill Pay generated the highest transaction value, approximately **18.98 million dataset units**.

This indicates that Bill Pay was the strongest product by transaction value in the simulated dataset.

### 8.4 Monthly Performance

July 2025 recorded the highest monthly transaction value, approximately **3.34 million dataset units**.

Monthly performance analysis helps identify periods of higher and lower transaction activity.

### 8.5 Acquisition Channel Data Quality

The analysis identified transaction value associated with the `Unknown` acquisition channel.

Because this represents unclassified acquisition information rather than a clearly identified marketing channel, the records should be investigated before using channel performance to make acquisition budget decisions.

### 8.6 Experiment Analysis

The experiment conversion results were:

| Experiment Group | Conversions | Participants | Conversion Rate |
|---|---:|---:|---:|
| Group A | 515 | 5,030 | 10.24% |
| Group B | 673 | 4,910 | 13.71% |

Group B recorded a conversion rate approximately **3.47 percentage points higher** than Group A.

The chi-square test produced:

- Chi-square statistic: 28.07
- Degrees of freedom: 1
- P-value: approximately 0.000000117

The result indicates a statistically significant association between experiment group and conversion outcome in the synthetic dataset.

However, statistical significance alone does not establish causation. Experiment design and implementation should be reviewed before making real-world product decisions.

## 9. Business Recommendations

Based on the analysis, the following recommendations are proposed:

1. **Improve acquisition data quality:** Investigate records assigned to the `Unknown` acquisition channel to improve the reliability of marketing performance analysis.
2. **Investigate geographic performance:** Examine the factors contributing to Nairobi's leading transaction value and assess whether successful strategies can be applied elsewhere.
3. **Strengthen product engagement:** Investigate Bill Pay's strong transaction value and identify opportunities to improve adoption of other payment products.
4. **Improve customer retention:** Use RFM segments and cohort retention results to identify customers who may benefit from targeted engagement.
5. **Monitor transaction trends:** Track monthly transaction volume and value to identify changes in customer activity.
6. **Validate experiment results:** Review experiment allocation, implementation and measurement before using the observed conversion difference to guide product decisions.

## 10. Key Deliverables

The completed project includes:

- Three Jupyter notebooks covering cleaning, exploratory data analysis and business analysis.
- Synthetic raw and cleaned datasets.
- Data quality audit and cleaning reports.
- Reusable Python cleaning functions.
- SQL queries and exported analytical results.
- Customer RFM segmentation and cohort retention analysis.
- KPI scorecard.
- Statistical experiment evaluation.
- Stakeholder Excel summary.
- Executive findings report.
- Executive summary PDF.
- Visual analytics report PDF.
- Supporting analytical charts in PNG format.
- PowerPoint capstone presentation.
- PDF version of the presentation.

## 11. How to Run the Project

### Requirements

Python 3 and the libraries listed in `requirements.txt` are required.

Install the dependencies using:

```bash
pip install -r requirements.txt
```

### Running the notebooks

Open the notebooks in Google Colab or a compatible Jupyter environment.

Run them in the following order:

1. `notebooks/01_cleaning.ipynb`
2. `notebooks/02_eda.ipynb`
3. `notebooks/03_analysis.ipynb`

The first notebook generates the synthetic datasets, performs data cleaning and exports the cleaned datasets.

The second notebook performs exploratory analysis, while the third notebook performs SQL-based business analysis and statistical testing.

## 12. Ethics and Privacy

This project uses synthetic data generated exclusively for educational and analytical purposes.

- No real customer records are used.
- No real names, telephone numbers, account numbers or PINs are included.
- Customer identifiers are pseudonymous.
- No confidential financial information is processed.
- Findings are illustrative and should not be interpreted as actual performance claims about a financial institution.

The project demonstrates analytical techniques while maintaining appropriate data privacy considerations.

## 13. Conclusion

The PesaPap capstone demonstrates an end-to-end data analytics workflow, from synthetic data generation and quality assessment to exploratory analysis, SQL querying, statistical testing and stakeholder reporting.

The project highlights how customer segmentation, acquisition analysis, transaction performance monitoring and retention analysis can support data-informed business decisions.

It also demonstrates the importance of data quality, reproducibility, statistical interpretation and responsible use of analytical findings.

## 14. Author

**Opolot Nelson**  
PLP Data Analytics Capstone Project – Track B

GitHub: [OpolotNelson](https://github.com/OpolotNelson)

Project Repository: [PesaPap Capstone](https://github.com/OpolotNelson/plp-capstone-b-opolot-nelson)
