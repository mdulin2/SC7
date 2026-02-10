## SQL Injection Challenge Series

Welcome to the SQL Injection challenge series! This multi-part challenge will teach you about different types of SQL injection vulnerabilities.

### How to Access

Connect to the challenge at `http://<IP>:8084`

You'll find a landing page with three progressively difficult challenges.

---

### Challenge 1: Basic SQL Injection

**Difficulty:** Easy

Bypass the login form to access the admin account and retrieve the flag.

**Hints:**
- Try logging in with a regular username and password first
- What happens if you use special characters like `'`?
- Use https://sqliteonline.com/ for testing out queries.

**Goal:** Successfully authenticate without knowing the correct password.

---

### Challenge 2: UNION-based SQL Injection

**Difficulty:** Medium

The product search page is vulnerable to SQL injection. Use a UNION-based attack to extract the flag from a hidden table.

**Hints:**
- The visible query returns 3 columns
- There's a hidden table called `secrets` in the database. The secrets table has columns: `id`, `key`, `value`
- SQL errors are displayed to help you understand the query structure
- Use https://sqliteonline.com/ for testing out queries.

**Goal:** Extract the flag from the `secrets` table using UNION SELECT.

---

### Challenge 3: Error-based SQL Injection

**Difficulty:** Hard

The user lookup endpoint is vulnerable to blind SQL injection. Extract the flag from the `admin_secrets` table using boolean-based blind SQL injection.

**Hints:**
- The endpoint only returns whether a user exists, not actual data
- Use a *side channel* to determine what happened.
- This challenges uses SQLite, which may have a slightly different syntax than standard SQL at times. Use https://sqliteonline.com/ for testing out queries.
- You will likely need to create a small script to solve this challenge. Doing this by hand is infeasible.

**Goal:** Extract the complete flag from the `admin_secrets` table despite not seeing direct output.

---

### Notes

- Each challenge uses a **completely separate database**, so you cannot use one challenge to access another's data
- All databases are **read-only** - you cannot modify tables or write files
- Flags are in the format: `SC7{...}`
