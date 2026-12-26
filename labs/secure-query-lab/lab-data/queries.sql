-- Secure query lab: every query in the write-up, in order.
-- Run with:  mariadb -vvv --table secure_query_lab < queries.sql

-- ===== PART A: the six investigation queries ================================

-- A1. Failed login attempts after 18:00
SELECT * FROM log_in_attempts
WHERE login_time > '18:00' AND success = 0;

-- A2. All attempts on 2022-05-09 or the day before
SELECT * FROM log_in_attempts
WHERE login_date = '2022-05-09' OR login_date = '2022-05-08';

-- A3. Attempts not from the United States (as first written)
SELECT * FROM log_in_attempts
WHERE NOT country = 'US' AND NOT country = 'USA';

-- A4. Marketing employees in East offices
SELECT * FROM employees
WHERE department = 'Marketing' AND office LIKE 'East%';

-- A5. Employees in Sales or Finance
SELECT * FROM employees
WHERE department = 'Sales' OR department = 'Finance';

-- A6. Everyone except Information Technology (as first written)
SELECT * FROM employees
WHERE NOT department = 'Information Technology';

-- ===== PART B: checks that test whether Part A answers the question ========

-- B1. Boundary: a failure at exactly 18:00:00 is excluded by ">"
SELECT event_id, username, login_time, success FROM log_in_attempts
WHERE login_time BETWEEN '18:00:00' AND '18:00:01' AND success = 0;
SELECT
  SUM(login_time >  '18:00:00' AND success = 0) AS failed_after_1800,
  SUM(login_time >= '18:00:00' AND success = 0) AS failed_from_1800
FROM log_in_attempts;

-- B2. "After hours" also means before opening. Failures from 00:00 to 07:59:
SELECT COUNT(*) AS failed_before_0800 FROM log_in_attempts
WHERE login_time < '08:00:00' AND success = 0;
-- Corrected after-hours query. The parentheses are required:
SELECT COUNT(*) AS failed_outside_0800_1800 FROM log_in_attempts
WHERE (login_time >= '18:00:00' OR login_time < '08:00:00') AND success = 0;
-- Same conditions without parentheses: AND binds first, so every attempt
-- from 18:00 onward is counted, successful or not.
SELECT COUNT(*) AS wrong_without_parentheses FROM log_in_attempts
WHERE login_time >= '18:00:00' OR login_time < '08:00:00' AND success = 0;

-- B3. NULL country: rows where the country is unknown are silently dropped by A3
SELECT COUNT(*) AS total_attempts,
       SUM(country IN ('US', 'USA'))                          AS from_us,
       SUM(country IS NULL)                                   AS country_unknown,
       SUM(NOT country = 'US' AND NOT country = 'USA')        AS returned_by_a3,
       SUM(country IS NULL OR country NOT IN ('US', 'USA'))   AS returned_by_fix
FROM log_in_attempts;
SELECT event_id, username, login_date, login_time, country, ip_address, success
FROM log_in_attempts WHERE country IS NULL;

-- B4. NULL department: the same gap in A6
SELECT COUNT(*) AS total_employees,
       SUM(department = 'Information Technology')                         AS in_it,
       SUM(department IS NULL)                                            AS department_unknown,
       SUM(NOT department = 'Information Technology')                     AS returned_by_a6,
       SUM(department IS NULL OR department <> 'Information Technology')  AS returned_by_fix
FROM employees;

-- B5. LIKE anchoring: 'East%' correctly excludes Northeast offices; '%East%' would not
SELECT employee_id, username, department, office FROM employees
WHERE department = 'Marketing' AND office LIKE '%East%';

-- B6. Attempts for usernames that are not employees at all
SELECT l.event_id, l.username, l.login_date, l.login_time, l.country, l.ip_address, l.success
FROM log_in_attempts AS l
LEFT JOIN employees AS e ON e.username = l.username
WHERE e.username IS NULL;

-- B7. Least data exposure: name the columns instead of SELECT *
SELECT event_id, username, login_date, login_time, country
FROM log_in_attempts
WHERE (login_time >= '18:00:00' OR login_time < '08:00:00') AND success = 0
ORDER BY login_date, login_time
LIMIT 10;

-- ===== PART C: parameterized query versus string concatenation =============

-- A hostile "username" value, as an attacker might type it into a search box.
SET @hostile = "nobody' OR '1'='1";

-- C1. Parameterized: the value is bound as data. No user has that name, so 0 rows.
PREPARE safe_lookup FROM
  'SELECT COUNT(*) AS rows_returned FROM employees WHERE username = ?';
EXECUTE safe_lookup USING @hostile;
DEALLOCATE PREPARE safe_lookup;

-- C2. Concatenated: the value becomes part of the SQL text. Every row is returned.
SET @unsafe_sql = CONCAT(
  'SELECT COUNT(*) AS rows_returned FROM employees WHERE username = ''', @hostile, '''');
SELECT @unsafe_sql AS statement_actually_executed;
PREPARE unsafe_lookup FROM @unsafe_sql;
EXECUTE unsafe_lookup;
DEALLOCATE PREPARE unsafe_lookup;
