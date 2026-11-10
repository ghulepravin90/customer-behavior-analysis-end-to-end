# Customer Behavior Analysis | Power BI DAX Measures

This document contains all Data Analysis Expressions (DAX) used in the **Customer Behavior & Segmentation Dashboard**.

---

## 1. Core Revenue & Volume KPIs

### Total Customers
```dax
Total Customers = 
COUNTROWS ( customer_transactions )
```

### Total Revenue
```dax
Total Revenue = 
SUM ( customer_transactions[purchase_amount] )
```

### Total Revenue Formatted (Thousands / Millions)
```dax
Total Revenue Formatted = 
VAR Rev = [Total Revenue]
RETURN
    SWITCH (
        TRUE (),
        Rev >= 1000000, FORMAT ( Rev / 1000000, "$ #,##0.00" ) & " M",
        Rev >= 1000, FORMAT ( Rev / 1000, "$ #,##0.0" ) & " K",
        FORMAT ( Rev, "$ #,##0.00" )
    )
```

### Average Order Value (AOV)
```dax
Average Order Value = 
DIVIDE ( [Total Revenue], [Total Customers], 0 )
```
*(Format as Currency `$#,##0.00`)*

### Average Customer Satisfaction Rating
```dax
Avg Review Rating = 
ROUND ( AVERAGE ( customer_transactions[review_rating] ), 2 )
```

### Cumulative Estimated Lifetime Value (LTV)
```dax
Total Estimated LTV = 
SUM ( customer_transactions[estimated_ltv] )
```

### Average Lifetime Value per Customer
```dax
Avg LTV per Customer = 
DIVIDE ( [Total Estimated LTV], [Total Customers], 0 )
```

---

## 2. Customer Frequency Segmentation Measures

### Loyal Customer Count
```dax
Loyal Customers Count = 
CALCULATE (
    [Total Customers],
    customer_transactions[customer_segment] = "Loyal Customers (25+ Purchases)"
)
```

### Loyal Customer Share of Base %
```dax
Loyal Customer Share % = 
DIVIDE ( [Loyal Customers Count], [Total Customers], 0 )
```
*(Format as Percentage `%`)*

### Loyal Segment Revenue Contribution %
```dax
Loyal Revenue Share % = 
VAR LoyalRev = CALCULATE ( [Total Revenue], customer_transactions[customer_segment] = "Loyal Customers (25+ Purchases)" )
RETURN
    DIVIDE ( LoyalRev, [Total Revenue], 0 )
```

### Regular Customer Revenue Share %
```dax
Regular Revenue Share % = 
VAR RegRev = CALCULATE ( [Total Revenue], customer_transactions[customer_segment] = "Regular Customers (8-24 Purchases)" )
RETURN
    DIVIDE ( RegRev, [Total Revenue], 0 )
```

### Occasional Customer Revenue Share %
```dax
Occasional Revenue Share % = 
VAR OccRev = CALCULATE ( [Total Revenue], customer_transactions[customer_segment] = "Occasional / New (1-7 Purchases)" )
RETURN
    DIVIDE ( OccRev, [Total Revenue], 0 )
```

---

## 3. Discount & Promotional Sensitivity Measures

### Discounted Orders Count
```dax
Discounted Orders = 
CALCULATE (
    [Total Customers],
    customer_transactions[discount_applied] = "Yes"
)
```

### Discount Penetration Rate %
```dax
Discount Rate % = 
DIVIDE ( [Discounted Orders], [Total Customers], 0 )
```

### Full-Price (Non-Discounted) Revenue
```dax
Full Price Revenue = 
CALCULATE (
    [Total Revenue],
    customer_transactions[discount_applied] = "No"
)
```

### Promo Code Utilization Rate %
```dax
Promo Code Usage % = 
DIVIDE (
    CALCULATE ( [Total Customers], customer_transactions[promo_code_used] = "Yes" ),
    [Total Customers],
    0
)
```

---

## 4. Shipping & Subscription Behavioral Measures

### Subscription Adoption Rate %
```dax
Subscription Adoption % = 
DIVIDE (
    CALCULATE ( [Total Customers], customer_transactions[subscription_status] = "Yes" ),
    [Total Customers],
    0
)
```

### Express Shipping Share %
```dax
Express Shipping % = 
DIVIDE (
    CALCULATE ( [Total Customers], customer_transactions[shipping_type] IN { "Express", "Next Day Air" } ),
    [Total Customers],
    0
)
```
