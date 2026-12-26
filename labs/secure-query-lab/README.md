# Secure Query Lab — Investigating Login Activity with SQL Filters

**Author:** Ivan Rozenblad
**Type:** SQL security lab / log investigation
**Environment (validated run):** Ubuntu 24.04.5 LTS (x86_64) cloud lab container; MariaDB 10.11.14
**Tables used:** `log_in_attempts` (200 rows), `employees` (60 rows) — synthetic, in [`lab-data/`](./lab-data/)
**Status:** ✅ Validated on Linux, 2026-12-26 — every query run against a reproducible dataset; macOS re-run pending

---

## Executive Summary

As a security analyst, I used SQL filters to investigate suspicious authentication activity
and to scope a security update. Working against a `log_in_attempts` table and an `employees`
table, I applied `WHERE` clauses with comparison operators, pattern matching, and the
logical operators `AND`, `OR`, and `NOT` to isolate the records relevant to each task.

I then tested whether each query actually answered the question it was written for. Three
did not: one missed a boundary value and half of the "after hours" window, and two silently
dropped rows where a value was unknown (`NULL`). Each gap is shown with row counts and
corrected in [Findings](#findings-where-the-first-queries-fell-short). The lab closes by
demonstrating, on the same data, why application code must use parameterized queries.

> **Evidence scope:** the scenario comes from a training exercise. The data here is
> synthetic: I generate it with a fixed-seed script so anyone can load the identical rows
> and get the identical results. Every number in this document comes from one real run,
> recorded in [`./artifacts/query-results.txt`](./artifacts/query-results.txt).

---

## Objectives

- Retrieve failed login attempts that occurred **after business hours**.
- Retrieve all login attempts on a specific suspicious date.
- Retrieve login attempts that originated **outside an authorized country**.
- Scope a security update by selecting employees in specific departments or offices.
- Verify each result against independent counts instead of trusting the query.

---

## Lab Data

| File | Purpose |
|---|---|
| [`lab-data/schema.sql`](./lab-data/schema.sql) | Creates a dedicated `secure_query_lab` database and both tables |
| [`lab-data/seed.sql`](./lab-data/seed.sql) | 60 employees and 200 login attempts |
| [`lab-data/generate_seed.py`](./lab-data/generate_seed.py) | Regenerates `seed.sql` byte-for-byte (fixed seed, no dependencies) |
| [`lab-data/queries.sql`](./lab-data/queries.sql) | Every query in this write-up, in order |
| [`lab-data/SHA256SUMS`](./lab-data/SHA256SUMS) | Checksums for the four files above |

No real people or systems are represented. Usernames and device IDs are invented, and all IP
addresses come from the RFC 5737 documentation ranges, which are never routed on the
internet.

The data deliberately includes the awkward cases a real log has:

| Edge case | Where | Why it is there |
|---|---|---|
| Country stored as both `US` and `USA` (also `CAN`/`CANADA`, `MEX`/`MEXICO`) | `log_in_attempts.country` | Inconsistent values from different log sources |
| Country is `NULL` on 4 attempts | events 34, 89, 141, 172 | Geolocation lookup failed |
| A failed attempt at exactly `18:00:00` and one at `18:00:01` | events 15, 58 | Tests the boundary of "after 18:00" |
| Failed attempts for `admin` and `root`, which are not employees | events 102–104 | Account-guessing pattern |
| Department is `NULL` for 2 employees | employees 1007, 1023 | Contractors with no department recorded |
| Marketing staff in `Northeast-…` offices | employees 1030, 1041 | Tests that `LIKE 'East%'` is anchored at the start |

---

## Investigation & Queries

Row counts are from the recorded run.

### 1. After-hours failed login attempts

```sql
SELECT *
FROM log_in_attempts
WHERE login_time > '18:00' AND success = 0;
```

- `login_time > '18:00'` keeps attempts later than 18:00.
- `success = 0` keeps only **failed** attempts.
- `AND` requires both conditions.

**Returned 18 rows.** See [Finding 1](#finding-1-after-1800-missed-the-boundary-and-the-early-morning).

### 2. All login attempts on a suspicious date

```sql
SELECT *
FROM log_in_attempts
WHERE login_date = '2022-05-09' OR login_date = '2022-05-08';
```

- `OR` returns rows matching **either** date, widening the window around the event.

**Returned 94 rows.** An equivalent, shorter form is `WHERE login_date IN ('2022-05-08', '2022-05-09')`.

### 3. Login attempts outside an authorized country

```sql
SELECT *
FROM log_in_attempts
WHERE NOT country = 'US' AND NOT country = 'USA';
```

- `NOT` negates each condition; two are needed because the data uses both spellings.

**Returned 51 rows.** See [Finding 2](#finding-2-not-silently-drops-rows-where-the-value-is-unknown).

### 4. Scoping a security update by department

```sql
-- Employees in the Marketing department, East offices only
SELECT *
FROM employees
WHERE department = 'Marketing' AND office LIKE 'East%';
```

- `LIKE 'East%'` matches any office whose name **starts with** "East".

**Returned 5 rows.** The two Marketing employees in `Northeast-…` offices are correctly
excluded. Had I written `LIKE '%East%'`, the query would have returned 7 rows and pulled in
the wrong offices.

```sql
-- Employees in either Sales or Finance
SELECT *
FROM employees
WHERE department = 'Sales' OR department = 'Finance';
```

**Returned 16 rows** (9 Sales, 7 Finance).

```sql
-- All employees EXCEPT those in Information Technology
SELECT *
FROM employees
WHERE NOT department = 'Information Technology';
```

**Returned 40 rows.** See [Finding 2](#finding-2-not-silently-drops-rows-where-the-value-is-unknown).

---

## Findings: where the first queries fell short

### Finding 1: "after 18:00" missed the boundary and the early morning

Two separate gaps in query 1:

| Check | Result |
|---|---|
| Failed attempts with `login_time > '18:00:00'` | 18 |
| Failed attempts with `login_time >= '18:00:00'` | 19 — the failure at exactly `18:00:00` (event 15) was excluded |
| Failed attempts before `08:00:00` | **23** — none of these are returned by query 1 |

"After business hours" includes the hours before opening. The original query returned 18 of
the 42 out-of-hours failures and missed the three `admin`/`root` attempts at 02:11–02:13,
which are the most suspicious rows in the table. Corrected query:

```sql
SELECT event_id, username, login_date, login_time, country
FROM log_in_attempts
WHERE (login_time >= '18:00:00' OR login_time < '08:00:00') AND success = 0;
```

**Returns 42 rows.** The parentheses are required. `AND` binds more tightly than `OR`, so
without them the condition reads "from 18:00 onward, *or* (before 08:00 and failed)" and
returns **62 rows**, 20 of which are successful evening logins.

### Finding 2: `NOT` silently drops rows where the value is unknown

In SQL, comparing `NULL` to anything yields "unknown", not true or false, and `NOT unknown`
is still unknown. A `WHERE` clause keeps only rows that evaluate to true, so rows with a
`NULL` country never appear in query 3 — even though "we could not determine the country"
is exactly what an analyst should look at.

| Count | Value |
|---|---|
| Total attempts | 200 |
| From `US` or `USA` | 145 |
| Country unknown (`NULL`) | 4 |
| Returned by query 3 | 51 |
| Should be returned (200 − 145) | **55** |

Corrected query:

```sql
SELECT *
FROM log_in_attempts
WHERE country IS NULL OR country NOT IN ('US', 'USA');
```

**Returns 55 rows.** The same gap exists in the "everyone except IT" query: 60 employees,
18 in IT, so 42 should be returned, but it returned 40 because 2 employees have no
department recorded. For a security update, those two people would not have been patched.
Corrected form: `WHERE department IS NULL OR department <> 'Information Technology'`
(**42 rows**).

### Finding 3: attempts against accounts that do not exist

None of the filters above ask whether the username is real. Joining the two tables does:

```sql
SELECT l.event_id, l.username, l.login_date, l.login_time, l.country, l.ip_address, l.success
FROM log_in_attempts AS l
LEFT JOIN employees AS e ON e.username = l.username
WHERE e.username IS NULL;
```

**Returns 3 rows:** failed attempts for `admin`, `root`, `admin` at 02:11, 02:12 and 02:13 on
2022-05-09, from three addresses in the same network. Guessing default account names a
minute apart is a recognizable pattern that single-table filters cannot surface.

---

## Parameterized Query Versus String Concatenation

The queries above are typed by an analyst. When application code builds a query from user
input, the input must be bound as a parameter. I tested both approaches with the same
hostile value, `nobody' OR '1'='1`, as a username to look up:

| Approach | Statement the server executed | Rows returned |
|---|---|---|
| Parameterized (`WHERE username = ?`, value bound with `EXECUTE … USING`) | The value is compared as a literal string | **0** — no user has that name |
| Concatenated into the SQL text | `… WHERE username = 'nobody' OR '1'='1'` | **60** — every employee |

With concatenation the quote in the input closed the string, and the rest of the input
became SQL. With a bound parameter the input can never change the structure of the
statement. The demonstration uses server-side `PREPARE`/`EXECUTE`; in application code the
equivalent is the database driver's parameter binding.

---

## Results

| Task | Query as first written | Rows | Complete? | Corrected rows |
|---|---|---|---|---|
| After-hours failed logins | `login_time > '18:00' AND success = 0` | 18 | No — boundary and early morning missed | 42 |
| Suspicious-date attempts | `OR` on two dates | 94 | Yes | — |
| Out-of-country attempts | `NOT … AND NOT …` | 51 | No — 4 unknown-country rows dropped | 55 |
| Marketing, East offices | `AND` with `LIKE 'East%'` | 5 | Yes | — |
| Sales or Finance | `OR` | 16 | Yes | — |
| Everyone except IT | `NOT department = …` | 40 | No — 2 employees with no department dropped | 42 |

---

## Run It Yourself

Requires MariaDB. On macOS with Homebrew (not yet run by me on macOS — the Linux run above
is the evidence):

```bash
brew install mariadb
brew services start mariadb
```

From the `lab-data/` directory:

```bash
shasum -a 256 -c SHA256SUMS
```

```bash
mariadb < schema.sql && mariadb secure_query_lab < seed.sql
```

```bash
mariadb -vvv --table secure_query_lab < queries.sql | sed -E 's/ \([0-9.]+ sec\)//' > my-results.txt
```

```bash
diff my-results.txt ../artifacts/query-results.txt && echo "identical"
```

The `sed` step removes query timings, which differ on every run. A different MariaDB
version may word a status line differently; the result tables and row counts should match.
The queries use standard syntax, but I have only run them on MariaDB, not MySQL.

Clean up afterwards:

```bash
mariadb -e "DROP DATABASE secure_query_lab"
```

```bash
brew services stop mariadb
```

---

## Security Considerations

- **Least data exposure:** `SELECT *` returns every column, including IP addresses the task
  may not need. The corrected queries name their columns. I kept `SELECT *` in the six
  original queries to show them as first written.
- **Parameterize in application code:** demonstrated above. Never build SQL by concatenating
  input.
- **`NULL` is a detection gap:** any filter built on `NOT`, `<>` or `NOT IN` should say
  explicitly what happens to unknown values.
- **Check the count:** each finding here was caught by comparing the query's row count with
  an independent count (total minus the excluded group). A query that runs without error is
  not evidence that it returned the right rows.
- **Data normalization matters:** `US`/`USA` forces every query to list both spellings, and a
  new variant such as `U.S.` would be missed. Normalizing on ingest is the durable fix.
- **Scope of this lab:** it runs as the local database administrator against a throwaway
  database. It does not cover database accounts, privileges, or auditing. In production an
  analyst would query through a read-only account granted `SELECT` on the specific tables.

---

## Screenshots

These images are rendered from the recorded session, not photographs of a desktop window;
the text in them is the unmodified command output.

**Checksum verification, data load, and row counts**

![Checksums OK, schema and seed loaded, row counts per table and country](./screenshots/data-load.png)

**Finding 2: rows with an unknown country dropped by `NOT`**

![Counts showing 51 rows returned where 55 were expected, and the four NULL-country rows](./screenshots/null-country-finding.png)

**Parameterized query versus string concatenation**

![Bound parameter returns 0 rows; concatenated input returns all 60](./screenshots/parameterized-vs-concatenated.png)

---

*Performed in a controlled lab environment on a synthetic dataset. No production or
personal data was used.*
