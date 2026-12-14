
-- Create database
CREATE DATABASE Cybersecurity_Analysis;

USE Cybersecurity_Analysis;

-- Create login logs table
CREATE TABLE login_logs (
    login_id INT PRIMARY KEY,
    timestamp DATETIME,
    username VARCHAR(100),
    source_ip VARCHAR(50),
    country VARCHAR(50),
    login_status VARCHAR(20),
    failure_reason VARCHAR(100)
);

-- 1. Total login records
SELECT COUNT(*) AS total_logins
FROM login_logs;

-- 2. Successful and failed logins
SELECT
    login_status,
    COUNT(*) AS total
FROM login_logs
GROUP BY login_status;

-- 3. Failed login attempts by IP
SELECT
    source_ip,
    COUNT(*) AS failed_attempts
FROM login_logs
WHERE login_status = 'Failed'
GROUP BY source_ip
ORDER BY failed_attempts DESC;

-- 4. Failed logins by country
SELECT
    country,
    COUNT(*) AS failed_attempts
FROM login_logs
WHERE login_status = 'Failed'
GROUP BY country
ORDER BY failed_attempts DESC;

-- 5. Failed logins by username
SELECT
    username,
    COUNT(*) AS failed_attempts
FROM login_logs
WHERE login_status = 'Failed'
GROUP BY username
ORDER BY failed_attempts DESC;

-- 6. Hourly login activity
SELECT
    HOUR(timestamp) AS login_hour,
    COUNT(*) AS total_logins
FROM login_logs
GROUP BY HOUR(timestamp)
ORDER BY login_hour;

-- 7. Identify IPs with repeated failed attempts
SELECT
    source_ip,
    COUNT(*) AS failed_attempts
FROM login_logs
WHERE login_status = 'Failed'
GROUP BY source_ip
HAVING COUNT(*) >= 10
ORDER BY failed_attempts DESC;
