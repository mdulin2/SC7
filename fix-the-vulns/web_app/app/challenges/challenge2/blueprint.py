from flask import Blueprint, request, render_template_string
from sessions import session_required
from challenges.challenge2.snippet import handle_submit
from user_submissions import load_submitted_module


bp = Blueprint('challenge2', __name__, url_prefix="/challenges/2/app")


@bp.route('/', methods=['GET'])
@session_required
def home(user_id):
    return render_template_string(layout, name=product["name"], description=product["description"],
                                  price=product["price"])


@bp.route('/', methods=['POST'])
@session_required
def handle_form(user_id):
    error = None
    dyn_mod = load_submitted_module(user_id, 2)

    try:
        if dyn_mod.handle_submit:
            subtotal = dyn_mod.handle_submit(request)
        else:
            subtotal = handle_submit(request)
    except ValueError:
        subtotal = 0
        error = "Invalid input!"

    return render_template_string(layout, name=product["name"], description=product["description"],
                                  price=product["price"], added=not error, subtotal=subtotal, error=error)


product = {
    "name": "Shiny Widget",
    "description": "A new object that is released this year by Company Co.",
    "price": 10
}


layout = """
<html>
<head>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css">
    <style>body { padding: 1rem; }</style>
    <title>ABC Store</title>
</head>
<body>
  <header>
    <h1>ABC Store</h1>
  </header>
  <main class="container">
    <section>
      <article>
        <h4>{{ name }} <small>${{ price }}</small></h4>
        <p>{{ description }}</p>
      </article>
      <form action="/challenges/2/app" method="POST">
        <label for="qty">Quantity:</label>
        <input name="price" type="hidden" value={{ price }}></input>
        <fieldset role="group">
          <input id="qty" name="qty" type="number" value="1"></input>
          <button type="submit">Add&nbsp;to&nbsp;cart</button>
        </fieldset>
      </form>
      {% if error %}
        <error>{{ error }}</error>
      {% endif %}
      {% if added %}
        <p>Thanks for adding stuff to your cart!</p>
        <p>Give us ${{ subtotal }} and we'll send you your new shiny objects!</p>
      {% endif %}
    </section>
  </main>
</body>
</html>
"""
