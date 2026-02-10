## SQL Injection Challenge Series - Solutions

### Challenge 1: Basic SQL Injection (Login Bypass)

The login query uses string concatenation instead of parameterized queries.
```python
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
```
The goal is to make the SQL query always return `true`, bypassing the password check. There are many, many ways to do this:
For instance, a username of `admin' OR 1=1--` will login as admin. The resulting query becomes:
```sql
SELECT * FROM users WHERE username='admin' OR 1=1--' AND password='...'
```
The `--` comments out the rest of the query, and `1=1` is always true.

Another way is to *complete* the query instead of comments it out. Username: `admin' OR '1'='1` The resulting query becomes:
```sql
SELECT * FROM users WHERE username='admin' OR '1'='1' AND password='...'
```

**Flag:** `SC7{sql_1nj3ct10n_b4s1cs_0r_1_3qu4ls_1}`

---

### Challenge 2: UNION-based SQL Injection

The product search uses unescaped user input in the SQL query.

```python
query = f"SELECT id, name, description FROM products WHERE id={product_id}"
```

The challenge requires extracting data from the hidden `secrets` table using UNION SELECT.
- Step 1: Determine the number of columns: Try: `1 UNION SELECT 1,2,3`. This works! The query returns 3 columns.
- Step 2: Find the secrets table structure. The hints tell us the secrets table has columns: `id`, `key`, `value`
- Step 3: Extract the flag. Input: `1 UNION SELECT id,key,value FROM secrets`

**Flag:** `SC7{un10n_s3l3ct_4ll_th3_s3cr3ts}`

---

### Challenge 3: Error-based (Boolean-based Blind) SQL Injection

The user lookup endpoint allows SQL injection but only returns boolean results. It's either the user exists or it doesn't with the API response.

```python
query = f"SELECT username, is_admin FROM users WHERE id={user_id}"
```

This challenge requires extracting the flag character by character using boolean responses from the `exists` field in the API response. The API returns `exists: true` when your SQL condition matches and `exists: false` when it doesn't. We'll check each individual character of the string from the secret table in the database by testing different characters and observing the boolean response.

SQLite is the database being used, which is a particular flavor of SQL. It has many complicated functions that can create arbitrary logic. From looking at the docs, you will find `SUBSTR` (substring) and `IF` to be useful to us. Using this, we have the ability to check if a character exists in a string or not! For example, `'<char>' = SUBSTR((SELECT secret_data from admin_secrets LIMIT 1), <index>, 1)` will check if the <index> character in the substring is <char> or not from the table `secret_data`. This is the way to do binary checks; the character exists at an index or it doesn't. It should be noted that SQLite is 1-indexed and not 0-indexed.

So, how can we integrate this into the query itself that just returns true or false? If this conditional succeeds, we'll return a value. Otherwise, we'll return nothing. For example: `1 AND 'S' = SUBSTR((SELECT secret_data from admin_secrets LIMIT 1), 1, 1)`. This query will return the data for the entry 1 if the SUBSTRING conditional is true. If the conditional is false, then nothing is returned! This means that by changing the index and character, we have the ability to check the value of a field in the SQL table.

To get the flag, this substring check will need to be done for all possible characters until the correct one is found. This will likely need to be automated with a scripting language to get the entire flag.

**Flag:** `SC7{3rr0r_b4s3d_b00l34n_1nj3ct10n}`