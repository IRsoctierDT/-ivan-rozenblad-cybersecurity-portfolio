-- Schema for the secure query lab. Creates a dedicated database so the lab
-- never touches any other data on the server.
CREATE DATABASE IF NOT EXISTS secure_query_lab
  CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE secure_query_lab;

DROP TABLE IF EXISTS log_in_attempts;
DROP TABLE IF EXISTS employees;

CREATE TABLE employees (
  employee_id INT          NOT NULL PRIMARY KEY,
  device_id   CHAR(12)     NULL,
  username    VARCHAR(32)  NOT NULL UNIQUE,
  department  VARCHAR(40)  NULL,
  office      VARCHAR(20)  NOT NULL
);

CREATE TABLE log_in_attempts (
  event_id    INT          NOT NULL PRIMARY KEY,
  username    VARCHAR(32)  NOT NULL,
  login_date  DATE         NOT NULL,
  login_time  TIME         NOT NULL,
  country     VARCHAR(10)  NULL,
  ip_address  VARCHAR(15)  NOT NULL,
  success     TINYINT(1)   NOT NULL,
  CONSTRAINT chk_success CHECK (success IN (0, 1))
);
