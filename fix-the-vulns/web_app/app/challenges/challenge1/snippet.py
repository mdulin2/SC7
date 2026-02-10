from challenges.challenge1.app import InsufficientFundsError, InvalidInputError

"""
Note: All four challenges are written in Python
"""

def handle_submit(balance, amount):
    try:
        amount = int(amount)
    except ValueError:
        raise InvalidInputError()

    # BEGIN EDITABLE

    if balance - amount < 0:
        raise InsufficientFundsError()

    new_balance = balance - amount

    # END EDITABLE

    return new_balance
