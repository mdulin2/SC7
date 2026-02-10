import random
from models import ChallengeTestResult


def test_challenge(dyn_mod):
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

