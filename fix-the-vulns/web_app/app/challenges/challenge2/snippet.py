from challenges.challenge2.app import fetch_product, InvalidInputError

"""
Note: fetch_product returns product data as a dict
{
    "name": "Shiny Widget",
    "description": "A new object that is released this year by Company Co.",
    "price": 10
}
"""


def handle_submit(request):
    product = fetch_product()

    # BEGIN EDITABLE

    qty = request.form.get('qty')
    price = request.form.get('price')

    # END EDITABLE

    subtotal = int(qty) * int(price)

    return subtotal
