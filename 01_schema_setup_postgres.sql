-- ====================================================================
-- Customer Behavior Analysis | PostgreSQL Schema Setup
-- Author: Pravin Ghule
-- ====================================================================

DROP TABLE IF EXISTS customer_transactions CASCADE;

CREATE TABLE customer_transactions (
    customer_id VARCHAR(20) PRIMARY KEY,
    age INTEGER NOT NULL CHECK (age >= 18 AND age <= 100),
    age_group VARCHAR(30) NOT NULL,
    gender VARCHAR(20) NOT NULL,
    item_purchased VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    purchase_amount NUMERIC(10, 2) NOT NULL CHECK (purchase_amount > 0),
    location VARCHAR(50) NOT NULL,
    size VARCHAR(10) NOT NULL,
    color VARCHAR(30) NOT NULL,
    season VARCHAR(20) NOT NULL,
    review_rating NUMERIC(3, 1) NOT NULL CHECK (review_rating >= 1.0 AND review_rating <= 5.0),
    subscription_status VARCHAR(10) NOT NULL,
    shipping_type VARCHAR(50) NOT NULL,
    discount_applied VARCHAR(10) NOT NULL,
    promo_code_used VARCHAR(10) NOT NULL,
    discount_sensitivity VARCHAR(50) NOT NULL,
    previous_purchases INTEGER NOT NULL CHECK (previous_purchases >= 0),
    customer_segment VARCHAR(50) NOT NULL,
    estimated_ltv NUMERIC(12, 2) NOT NULL,
    payment_method VARCHAR(50) NOT NULL,
    frequency_of_purchases VARCHAR(30) NOT NULL
);

-- Performance Indexes
CREATE INDEX idx_cust_gender ON customer_transactions(gender);
CREATE INDEX idx_cust_age_group ON customer_transactions(age_group);
CREATE INDEX idx_cust_segment ON customer_transactions(customer_segment);
CREATE INDEX idx_cust_category ON customer_transactions(category);
CREATE INDEX idx_cust_shipping ON customer_transactions(shipping_type);
CREATE INDEX idx_cust_discount ON customer_transactions(discount_applied);

-- Ingestion command for PostgreSQL
-- \copy customer_transactions FROM 'cleaned_customer_behavior.csv' WITH (FORMAT csv, HEADER true);
