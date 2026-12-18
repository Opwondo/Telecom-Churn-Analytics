
-- =====================================================
-- Telecom Customer Churn Analytics
-- Database and Table Creation
-- =====================================================

CREATE DATABASE IF NOT EXISTS telecom_churn_db;

USE telecom_churn_db;

CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(20) NOT NULL,
    gender VARCHAR(10) DEFAULT NULL,
    senior_citizen TINYINT DEFAULT NULL,
    partner VARCHAR(3) DEFAULT NULL,
    dependents VARCHAR(3) DEFAULT NULL,
    tenure INT DEFAULT NULL,
    phone_service VARCHAR(3) DEFAULT NULL,
    multiple_lines VARCHAR(20) DEFAULT NULL,
    internet_service VARCHAR(20) DEFAULT NULL,
    online_security VARCHAR(25) DEFAULT NULL,
    online_backup VARCHAR(25) DEFAULT NULL,
    device_protection VARCHAR(25) DEFAULT NULL,
    tech_support VARCHAR(25) DEFAULT NULL,
    streaming_tv VARCHAR(25) DEFAULT NULL,
    streaming_movies VARCHAR(25) DEFAULT NULL,
    contract VARCHAR(20) DEFAULT NULL,
    paperless_billing VARCHAR(3) DEFAULT NULL,
    payment_method VARCHAR(30) DEFAULT NULL,
    monthly_charges DECIMAL(10,2) DEFAULT NULL,
    total_charges DECIMAL(10,2) DEFAULT NULL,
    churn VARCHAR(3) DEFAULT NULL,

    PRIMARY KEY (customer_id)
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;
