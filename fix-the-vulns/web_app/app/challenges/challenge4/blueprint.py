from flask import session, Blueprint, request, render_template_string

from user_submissions import load_submitted_module
from challenges.challenge4.app import get_user_info
from challenges.challenge4.snippet import update_user_profile
from sessions import session_required

bp = Blueprint('challenge4', __name__, url_prefix="/challenges/4/app")


@bp.route("/")
@session_required
def home(user_id):
    user = get_user_info()
    name = user["name"]
    bio = user["bio"]
    role = user["role"]

    return render_template_string(layout_profile, name=name, bio=bio, role=role)


@bp.route('/', methods=['POST'])
@session_required
def handle_form(user_id):
    dyn_mod = load_submitted_module(user_id, 4)
    if dyn_mod.update_user_profile:
        user = dyn_mod.update_user_profile(request.form)
    else:
        user = update_user_profile(request.form)

    name = user["name"]
    bio = user["bio"]
    role = user["role"]

    return render_template_string(layout_profile, name=name, bio=bio, role=role)



layout_profile = """
<html>
<head>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css">
    <style>body { padding: 1rem; }</style>
    <title>Update Your Profile</title>
</head>
<body>
  <header>
    <h1>Update Profile</h1>
  </header>
  <main class="container">
    <article>
      <p>Hello, {{ name }} (Role: {{ role }})</p>
      {% if error %}
        <div>{{ error }}</div>
      {% endif %}
    </article>
    <section>
      <form action="/challenges/4/app" method="POST">
        <label for="name">Name: </label>
        <input name="name" type="text" value="{{ name }}"></input>
        <label for="bio">Bio: </label>
        <textarea id="bio" name="bio">{{ bio }}</textarea>
        <button type="submit">Update</button>
      </form>
    </section>
  </main>
</body>
</html>
"""
