class InsufficientFundsError(ValueError):
    def __init__(self):
        super().__init__("Insufficient funds!")


class InvalidInputError(ValueError):
    def __init__(self):
        super().__init__("Invalid input!")
