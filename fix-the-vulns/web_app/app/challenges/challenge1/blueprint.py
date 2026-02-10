from flask import Blueprint, request, render_template_string, session
from sessions import session_required
from challenges.challenge1.snippet import handle_submit
from user_submissions import load_submitted_module

bp = Blueprint('challenge1', __name__, url_prefix="/challenges/1/app")

@bp.route("/")
@session_required
def home(user_id):
    balance = session.get('balance')
    if balance is None:
        session['balance'] = 1000
    return render_template_string(layout, balance=balance)


@bp.route('/', methods=['POST'])
@session_required
def handle_form(user_id):
    error = None

    balance = session.get('balance')
    amount = request.form.get('amount')

    try:
        dyn_mod = load_submitted_module(user_id, 1)

        if dyn_mod.handle_submit:
            balance = dyn_mod.handle_submit(balance, amount)
        else:
            balance = handle_submit(balance, amount)
    except ValueError as ex:
        error = str(ex)

    if error:
        balance = session.get('balance')
        return render_template_string(layout, balance=balance, error=error)

    session['balance'] = balance

    return render_template_string(layout, amount=amount, balance=balance, error=error)


layout = """
<html>
<head>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css">
    <style>body { padding: 1rem; }</style>
    <title>XYZ Bank</title>
</head>
<body>
  <header>
    <h1>XYZ Bank</h1>
  </header>
  <main class="container">
    <section>
      <article>
        <p>Welcome to XYZ Bank!</p>
        <p>Your balance is: <em>${{ balance }}</em></p>
        {% if error %}
          <error>{{ error }}</error>
        {% endif %}
        {% if amount %}
          <p>${{ amount }} has been transferred!</p>
        {% endif %}
      </article>
    </section>
    <section>
      <div>
        <form action="/challenges/1/app" method="POST">
          <label for="amount">Transfer to Maxwell's Account:</label>
          <fieldset role="group">
            <input id="amount" name="amount" type="number"></input>
            <button type="submit">Transfer</button>
          </fieldset>
        </form>
      </div>
    </section>
  </main>
</body>
</html>
"""
