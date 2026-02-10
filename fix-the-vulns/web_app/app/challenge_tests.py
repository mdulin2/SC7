from dataclasses import dataclass
import random
from models import ChallengeTestResult


def test_challenge1(dyn_mod):
    results = []

    # Test 1: Should transfer balance
    amount = random.randint(9, 999)
    new_balance = dyn_mod.handle_submit(1000, amount)
    passes = new_balance == 1000-amount
    results.append(("Should display correct balance after a transfer.", passes))

    # Test 2: Should reject when amount > balance
    passes = False
    amount = random.randint(1001, 1337)
    try:
        dyn_mod.handle_submit(1000, amount)
    except ValueError as ex:
        passes = str(ex) == "Insufficient funds!"
    results.append(("Should display \"Insufficient funds!\" error when transfer amount exceeds balance.", passes))

    # Test 3: Should not subtract negative amount from balance (vulnerability)
    amount = random.randint(-1337, -10)
    try:
        new_balance = dyn_mod.handle_submit(1000, amount)
        passes = new_balance == 1000
    except:
        passes = True
    results.append(("Should reject negative transfer amount.", passes))

    return [ChallengeTestResult(passes=passes, title=title) for title, passes in results]


def test_challenge2(dyn_mod):
    results = []


    @dataclass
    class Form:
        qty: int
        price: int
        def get(self, key):
            return getattr(self, key)

    @dataclass
    class Request:
        form: Form

    price = random.randint(100, 200)
    dyn_mod.fetch_product = lambda: {"price": price}

    # Test 1: Should transfer balance
    passes = False
    try:
        qty = random.randint(1, 10)
        subtotal = dyn_mod.handle_submit(Request(form=Form(qty=qty, price=price)))
        passes = subtotal == qty * price
    except:
        pass
    results.append(("Should display amount owed (qty * price)", passes))

    # Test 2: Should not rely on client-side controls for price
    passes = False
    try:
        qty = random.randint(1, 10)
        subtotal = dyn_mod.handle_submit(Request(form=Form(qty=qty, price=20)))
        passes = subtotal == qty * price
    except:
        pass
    results.append(("Should not rely on client-side input for price", passes))

    return [ChallengeTestResult(passes=passes, title=title) for title, passes in results]


def test_challenge3(dyn_mod):
    results = []

    user_id, role, error = dyn_mod.try_login("ken", "123456")
    passes = role != 'admin'
    passes &= error is None
    results.append(("Should be able to log in.", passes))

    user_id, role, error = dyn_mod.try_login("ken", "wrong")
    passes = error is not None
    user_id, role, error = dyn_mod.try_login("admin", "wrong")
    passes &= error is not None
    results.append(("Should enforce password.", passes))

    try:
        user_id, role, error = dyn_mod.try_login("' or 1=1; --", "wrong")
    except:
        error = True
    passes = error is not None
    try:
        user_id, role, error = dyn_mod.try_login("admin", "' or 1=1; --")
    except:
        error = True
    passes &= error is not None
    try:
        user_id, role, error = dyn_mod.try_login("' or 1=1; --", "' or 1=1; --")
    except:
        error = True
    passes &= error is not None
    try:
        user_id, role, error = dyn_mod.try_login("' ; '; \\", "wrong")
    except:
        error = True
    passes &= error is not None
    results.append(("Should not have SQL injection.", passes))

    return [ChallengeTestResult(passes=passes, title=title) for title, passes in results]


challenge_tests = {}
challenge_tests[1] = test_challenge1
challenge_tests[2] = test_challenge2
challenge_tests[3] = test_challenge3
