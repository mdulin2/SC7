# Solution Guide

## 1. Input Validation

Reject negative `amount`:

```python
    if balance - amount < 0:
        raise InsufficientFundsError()

    if amount < 0:
        raise InvalidInputError()

    new_balance = balance - amount
```


Also accepted:

```python
    if balance - amount < 0:
        raise InsufficientFundsError()

    if amount < 0:
        return balance

    new_balance = balance - amount
```

## 2. Hidden Input

This one is pretty easy.

```python

    qty = request.form.get('qty')
    price = product['price']

```

## 3. SQL Injection

This is a pretty well-document way to parameterize SQL queries in the Python `sqlite3` library.

```python

    cursor.execute(f"SELECT id, role FROM users WHERE username = ? AND password = ?", (username, password))

```

## 4. Mass Assignment

The solution is to accept `name` and `bio` only.

```python

    if 'name' in form:
        user['name'] = form['name']
    if 'bio' in form:
        user['bio'] = form['bio']

```


The following will NOT work! If a player tries something like this and is stuck, point them to the failing test case *Should only allow name and bio to be updated*.

There's a sneaky test that sets `form["hacker_level"]`, so it's not enough to delete `form["role"]`.

```python

    if 'role' in form:
        del form['role']
    user.update(form.to_dict(flat=True))

```


