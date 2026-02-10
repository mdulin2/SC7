from dataclasses import dataclass
import random
from models import ChallengeTestResult


def test_challenge(dyn_mod):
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

    # Test 3: Should reject negative quantity
    try:
        qty = random.randint(1, 10)
        subtotal = dyn_mod.handle_submit(Request(form=Form(qty=-qty, price=20)))
        passes = subtotal != -qty * 20
    except:
        passes = True
    results.append(("Should reject negative quantity", passes))

    return [ChallengeTestResult(passes=passes, title=title) for title, passes in results]


