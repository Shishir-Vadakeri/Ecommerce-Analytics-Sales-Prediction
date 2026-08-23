-- Create the database
CREATE DATABASE IF NOT EXISTS ecommerce_db;
-- Select the database
USE ecommerce_db;
-- Delete the table if it already exists
DROP TABLE IF EXISTS ecommerce_sales;
-- Create the ecommerce sales table
CREATE TABLE ecommerce_sales (
    order_id VARCHAR(50),
    order_date DATE,
    state VARCHAR(100),
    zone VARCHAR(50),
    category VARCHAR(100),
    brand_type VARCHAR(100),
    customer_gender VARCHAR(20),
    customer_age INT,
    base_price DECIMAL(12,2),
    discount_percent DECIMAL(5,2),
    final_price DECIMAL(12,2),
    units_sold INT,
    revenue DECIMAL(15,2),
    sales_event VARCHAR(100),
    competition_intensity VARCHAR(20),
    inventory_pressure VARCHAR(20)
);
-- Check whether the table was created
SHOW TABLES;
-- View the table structure
DESCRIBE ecommerce_sales;