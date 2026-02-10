product = {
    "name": "Shiny Widget",
    "description": "A new object that is released this year by Company Co.",
    "price": 10
}

def fetch_product():
    return product

class InvalidInputError(ValueError):
    def __init__(self):
        super().__init__("Invalid input!")
