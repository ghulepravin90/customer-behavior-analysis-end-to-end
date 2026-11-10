# Customer Behavior Analysis | Interview Preparation Guide

This guide prepares you to speak about your flagship **End-to-End Customer Behavior Analysis** project during data analytics job interviews.

---

## 1. The 60-Second "Elevator Pitch"

**Question:** *"Can you walk me through your Customer Behavior Analysis project?"*

> **Sample Answer:**
> "In this project, I built an end-to-end data analytics workflow connecting **Python, PostgreSQL, and Power BI** to analyze retail transaction data across 1,500 customer records.
> 
> The project followed a three-tier pipeline:
> 1. **Data Cleaning & Engineering in Python:** Handled missing age records using median imputation, fixed unformatted currency strings with regex, standardized demographic categories, and engineered features like `Age_Group`, `Customer_Segment` (based on purchase frequency), and `Estimated_LTV`.
> 2. **Business Insights in PostgreSQL:** Ingested the cleaned data into relational tables and queried customer purchasing patterns across age brackets, gender, discount promotions, and shipping preferences.
> 3. **Interactive BI Dashboard in Power BI:** Created DAX measures for Average Order Value (AOV), segment revenue share, and discount penetration, designing a dark-slate dashboard for business stakeholders.
> 
> The key business finding was that **Loyal Customers (25+ purchases) made up only 19.5% of the customer base, but accounted for over 50% of total customer lifetime value ($1.23M)**, confirming the Pareto Principle and highlighting the ROI of customer retention over cold acquisition."

---

## 2. Technical Interview Questions & In-Depth Answers

### Q1: Why did you use Python for data cleaning instead of doing it in SQL or Power Query?
> **Answer:**
> "While SQL is great for querying and Power Query handles basic GUI cleaning, Python provides greater flexibility and programmatically repeatable pipeline steps:
> - Python allowed me to compute robust statistical summary statistics (like median imputation for missing ages) without complex SQL window subqueries.
> - Using regex in Python effortlessly cleaned dirty currency strings (e.g. ` $ 120.50 ` to `120.50`).
> - Feature engineering of complex logic (like LTV proxies and multi-condition discount sensitivity) was easier to version-control and automate for ongoing data feeds."

---

### Q2: How did you segment customers by purchase frequency?
> **Answer:**
> "I categorized customers based on their historical purchase count:
> - **Loyal Customers (25+ Purchases):** The highest-value repeat buyers.
> - **Regular Customers (8–24 Purchases):** Consistent, dependable shoppers.
> - **Occasional / New Customers (1–7 Purchases):** Recent or single-item buyers.
> 
> In SQL, I used conditional aggregation to quantify each segment's contribution to current revenue and projected lifetime value (LTV)."

---

### Q3: What did your analysis reveal about discounts and promotional codes?
> **Answer:**
> "Conventional wisdom often assumes discounts reduce Average Order Value (AOV). However, our analysis showed that:
> - Orders without discounts had an AOV of **$97.71**.
> - Orders where both a discount and a promo code were applied achieved an AOV of **$105.99** (+8.5% higher).
> 
> This proved that promo codes act as a powerful incentive for **basket-building** (customers add an extra item to qualify for the threshold discount)."

---

### Q4: How did you calculate Customer Lifetime Value (CLV/LTV) and AOV in Power BI?
> **Answer:**
> - For **Average Order Value (AOV)**:
>   ```dax
>   Average Order Value = DIVIDE ( [Total Revenue], [Total Customers], 0 )
>   ```
> - For **Loyal Segment Revenue Contribution %**:
>   ```dax
>   Loyal Revenue Share % = 
>   DIVIDE (
>       CALCULATE ( [Total Revenue], customer_transactions[customer_segment] = "Loyal Customers (25+ Purchases)" ),
>       [Total Revenue],
>       0
>   )
>   ```
> - Using `DIVIDE` guaranteed safe division by zero, and `CALCULATE` allowed filtering by customer segment."

---

## 3. Key Business Recommendations (Prescriptive Analytics)

When asked: *"What recommendations would you make to executive leadership based on your findings?"*

1. **Invest in Retention & VIP Loyalty Programs:**
   - Because 19.5% of customers drive over 50% of cumulative customer lifetime value, reallocating 15% of top-of-funnel ad spend into personalized VIP loyalty rewards (e.g., early access drops, free express shipping) generates higher net margin than cold ad acquisition.
2. **Optimize Threshold Promo Codes:**
   - Since promotional codes drive higher cart size ($105.99 vs $97.71), implement minimum-spend rules (e.g., "Spend $100, get $15 off") to maximize margin lift.
3. **Target Gen X & Seniors for High-Ticket Products:**
   - Customers aged 36+ generated over 70% of total revenue. Tailor product curation and marketing messaging toward quality and reliability rather than discount-heavy youth marketing.
