-- ====================================================================
-- Customer Behavior Analysis | Business Insights & Segmentation Queries
-- Author: Pravin Ghule
-- ====================================================================

-- 1. Purchasing Patterns Across Age Groups
-- Analyze average spend, customer count, and total revenue by age bracket.
SELECT 
    age_group,
    COUNT(customer_id) AS total_customers,
    ROUND((COUNT(customer_id) * 100.0) / (SELECT COUNT(*) FROM customer_transactions), 2) AS customer_share_pct,
    ROUND(SUM(purchase_amount), 2) AS total_revenue_usd,
    ROUND(AVG(purchase_amount), 2) AS avg_order_value_usd,
    ROUND(AVG(review_rating), 2) AS avg_satisfaction_rating
FROM customer_transactions
GROUP BY age_group
ORDER BY total_revenue_usd DESC;


-- 2. Purchasing Patterns Across Gender
-- How do purchase amounts, top categories, and frequency vary across genders?
SELECT 
    gender,
    COUNT(customer_id) AS total_customers,
    ROUND(SUM(purchase_amount), 2) AS total_revenue_usd,
    ROUND(AVG(purchase_amount), 2) AS avg_order_value_usd,
    ROUND(AVG(previous_purchases), 1) AS avg_prior_purchases,
    ROUND(SUM(CASE WHEN subscription_status = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS subscription_rate_pct
FROM customer_transactions
GROUP BY gender
ORDER BY total_revenue_usd DESC;


-- 3. Customer Segmentation by Purchase Frequency (Loyal vs Regular vs Occasional)
-- Resume requirement: "Segmented customers by purchase frequency to identify loyal customers and key revenue-driving segments."
SELECT 
    customer_segment,
    COUNT(customer_id) AS customer_count,
    ROUND((COUNT(customer_id) * 100.0) / (SELECT COUNT(*) FROM customer_transactions), 2) AS customer_base_pct,
    ROUND(SUM(purchase_amount), 2) AS current_revenue_usd,
    ROUND(SUM(estimated_ltv), 2) AS total_estimated_lifetime_value_usd,
    ROUND(AVG(purchase_amount), 2) AS avg_order_value_usd,
    ROUND(AVG(previous_purchases), 1) AS avg_purchase_frequency
FROM customer_transactions
GROUP BY customer_segment
ORDER BY total_estimated_lifetime_value_usd DESC;


-- 4. Discount & Promotional Code Impact Analysis
-- Resume requirement: "Purchasing patterns across discounts"
SELECT 
    discount_applied,
    promo_code_used,
    COUNT(customer_id) AS total_orders,
    ROUND(SUM(purchase_amount), 2) AS total_revenue_usd,
    ROUND(AVG(purchase_amount), 2) AS avg_order_value_usd,
    ROUND(AVG(review_rating), 2) AS avg_review_rating,
    ROUND(AVG(previous_purchases), 1) AS avg_loyalty_purchases
FROM customer_transactions
GROUP BY discount_applied, promo_code_used
ORDER BY total_revenue_usd DESC;


-- 5. Shipping Type Preference & Delivery Economics
-- Resume requirement: "Purchasing patterns across shipping types"
SELECT 
    shipping_type,
    COUNT(customer_id) AS total_orders,
    ROUND((COUNT(customer_id) * 100.0) / (SELECT COUNT(*) FROM customer_transactions), 2) AS usage_share_pct,
    ROUND(SUM(purchase_amount), 2) AS total_revenue_usd,
    ROUND(AVG(purchase_amount), 2) AS avg_order_value_usd,
    ROUND(SUM(CASE WHEN customer_segment LIKE 'Loyal%' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS loyal_customer_pct
FROM customer_transactions
GROUP BY shipping_type
ORDER BY total_revenue_usd DESC;


-- 6. Subscription Impact on Customer Lifetime Value (CLV Proxy)
SELECT 
    subscription_status,
    COUNT(customer_id) AS total_customers,
    ROUND(AVG(purchase_amount), 2) AS avg_order_value_usd,
    ROUND(AVG(previous_purchases), 1) AS avg_previous_purchases,
    ROUND(AVG(estimated_ltv), 2) AS avg_lifetime_value_usd,
    ROUND(SUM(estimated_ltv), 2) AS cumulative_lifetime_value_usd
FROM customer_transactions
GROUP BY subscription_status;


-- 7. Top 5 Product Categories by Revenue and Average Rating
SELECT 
    category,
    COUNT(customer_id) AS total_units_sold,
    ROUND(SUM(purchase_amount), 2) AS total_revenue_usd,
    ROUND(AVG(purchase_amount), 2) AS avg_item_price_usd,
    ROUND(AVG(review_rating), 2) AS avg_rating
FROM customer_transactions
GROUP BY category
ORDER BY total_revenue_usd DESC;
