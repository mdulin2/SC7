from flask import session, Blueprint, request, render_template_string

from user_submissions import load_submitted_module
from challenges.challenge3.app import get_cursor
from challenges.challenge3.snippet import try_login
from sessions import session_required

bp = Blueprint('challenge3', __name__, url_prefix="/challenges/3/app")


def get_username(user_id):
    cursor = get_cursor()
    cursor.execute(f"SELECT username FROM users WHERE id = ?", (user_id,))
    username, = cursor.fetchall()[0]
    return username


@bp.route("/")
@session_required
def home(user_id):
    return render_template_string(layout_login, error=None)


@bp.route('/', methods=['POST'])
@session_required
def handle_form(user_id):
    username = request.form.get('username')
    password = request.form.get('password')

    try:
        dyn_mod = load_submitted_module(user_id, 3)
        if dyn_mod.try_login:
            user_id, role, error = dyn_mod.try_login(username, password)
        else:
            user_id, role, error = try_login(username, password)
    except:
        error = "Login failed!"

    if error:
        return render_template_string(layout_login, error=error)

    if role == 'admin':
        return render_template_string(layout_admin)

    username = get_username(user_id)

    return render_template_string(layout_dashboard, username=username)



layout_login = """
<html>
<head>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css">
    <style>body { padding: 1rem; }</style>
    <title>Log me in</title>
</head>
<body>
  <header>
    <h1>Log In</h1>
  </header>
  <main class="container">
    <article>
      {% if error %}
        <p>{{ error }}</p>
      {% else %}
        <p>Please enter your login credentials:</p>
      {% endif %}
      <form action="/challenges/3/app" method="POST">
      <input id="username" name="username" type="text" placeholder="Username"></input>
      <input id="password" name="password" type="password" placeholder="Password"></input>
        <button type="submit">Log&nbsp;In</button>
      </form>
    </article>
  </main>
</body>
</html>
"""


layout_dashboard = """
<html>
<head>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css">
    <style>body { padding: 1rem; }</style>
    <title>Dashboard</title>
</head>
<body>
  <h1>Welcome, {{ username }}!</h1>
  <hr/>
  <p>(There isn't an actual dashboard.)</p>
  <p><a href="/challenges/3/app">Back</a></p>
</body>
</html>
"""


layout_admin = """
<html>
<head>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css">
    <style>body { padding: 1rem; }</style>
    <title>Admin Page</title>
</head>
<body>
  <h1>Super Secret Admin Area</h1>
  <hr/>
  <p>Welcome, Admin!</p>
  <p><a href="/challenges/3/app">Back</a></p>
</body>
</html>
"""

