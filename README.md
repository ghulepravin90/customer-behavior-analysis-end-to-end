# 🛍️ Customer Purchasing Behavior & Segmentation Analysis
### End-to-End Analytics Workflow: Python (ETL) ➔ PostgreSQL (Insights) ➔ Power BI (Dashboard)

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![DAX](https://img.shields.io/badge/DAX-Measures-orange?style=for-the-badge)](https://learn.microsoft.com/en-us/dax/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

An end-to-end retail business intelligence project analyzing 1,500 customer transaction records to uncover purchasing patterns across demographics, discount sensitivity, and shipping fulfillment preferences. Features a **3-tier data pipeline**: raw data wrangling in **Python**, business querying & customer segmentation in **PostgreSQL**, and executive visualization in **Power BI**.

---

## 📌 Three-Tier End-to-End Pipeline Architecture

```mermaid
flowchart LR
    A["Raw Data (CSV)<br/>Missing Ages, Dirty Strings"] -->|Python ETL Pipeline| B["Cleaned Dataset<br/>Feature Engineering"]
    B -->|PostgreSQL Schema| C["Relational Database<br/>Segmentation & Aggregations"]
    C -->|DirectQuery / CSV Load| D["Power BI Dashboard<br/>DAX KPIs & Slicers"]
```

1. **Tier 1 (Python Data Cleaning & Feature Engineering):**
   - Imputed missing and invalid age values using median distribution statistics.
   - Cleansed unformatted currency strings and whitespace using regular expressions.
   - Standardized categorical demographic strings.
   - Engineered new analytical columns: `Age_Group`, `Customer_Segment` (frequency-based), `Discount_Sensitivity`, and `Estimated_LTV`.
2. **Tier 2 (PostgreSQL Business Intelligence):**
   - Normalized database schema with primary keys and query-optimizing indexes.
   - Segmented customers by purchase frequency into **Loyal**, **Regular**, and **Occasional** cohorts.
   - Evaluated basket-size changes under promotional discounts and shipping methods.
3. **Tier 3 (Power BI Interactive Dashboard):**
   - Executive dark-slate interface with multi-dimensional slicers (Age Group, Gender, Segment, Shipping, Discount).
   - DAX formulas for Average Order Value (AOV), segment revenue share %, and customer satisfaction metrics.

---

## 📂 Repository File Structure

```
Customer_Behavior_Analysis_Project/
├── raw_customer_behavior.csv         # Raw transactional dataset (1,500 records)
├── generate_raw_data.py              # Synthetic raw dataset generator
├── data_cleaning_pipeline.py         # Python ETL script (Cleaning & Feature Engineering)
├── cleaned_customer_behavior.csv     # Cleaned, standardized, and enriched dataset
├── customer_behavior.db              # Pre-seeded SQLite database for instant local SQL execution
├── 01_schema_setup_postgres.sql      # PostgreSQL DDL table creation and indexes
├── 02_customer_insights.sql          # 7 business intelligence & segmentation SQL queries
├── run_sql_analysis.py               # Instant local query execution runner
├── dax_measures.md                   # Complete library of DAX formulas for Power BI
├── build_dashboard_preview.py        # Interactive HTML simulation compiler
├── customer_dashboard_preview.html   # Fully functional web preview of the dashboard
├── interview_qa_guide.md             # Interview elevator pitch, technical Q&A, and insights
└── README.md                         # Project documentation (this file)
```

---

## 💡 Key Business Findings & Strategic Takeaways

| Metric / Cohort | Finding | Strategic Action |
| :--- | :--- | :--- |
| **Loyal Customers (25+ purchases)** | Make up only **19.5% of the customer base**, but generate **over 50% ($1.23M) of total estimated lifetime value**. | Reallocate top-of-funnel acquisition budget into VIP retention loyalty programs. |
| **Discount & Promo Impact** | Orders with promo codes had an **8.5% higher AOV ($105.99 vs $97.71)** than non-discounted orders. | Promo codes drive basket-building; deploy minimum-spend threshold coupons ("Spend $100, save $15"). |
| **Demographic Spending** | **Gen X & Seniors (36+)** contribute over **70% of total revenue**, while Millennials hold the highest individual AOV ($102.90). | Focus premium product marketing and email campaigns on mature demographics. |
| **Shipping Preferences** | Express Shipping orders yielded the highest AOV (**$106.23**). | Offer free express shipping thresholds to incentivize larger order sizes. |

---

## 🚀 How to Run the End-to-End Project

### Step 1: Run Python Data Cleaning Pipeline
```bash
python data_cleaning_pipeline.py
```
*Cleans raw data, imputes missing values, and outputs `cleaned_customer_behavior.csv`.*

### Step 2: Execute SQL Business Insights
```bash
python run_sql_analysis.py
```
*Loads cleaned data into the local database and executes all segmentation queries.*

### Step 3: View the Interactive Power BI Simulation
- Double click [`customer_dashboard_preview.html`](customer_dashboard_preview.html) in your browser.
- Slicers for **Age Group, Gender, Customer Segment, Shipping Type, and Discount** dynamically recalculate KPIs and visual charts.

---

## 👤 Author & Contact

**Pravin Ghule**  
- **Location:** Pune, India  
- **Email:** ghulepravin90@gmail.com  
- **Phone:** +91 7020353723  
- **Specialization:** Data Analytics | SQL | Python (Pandas/ETL) | Power BI | DAX
