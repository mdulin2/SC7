from flask import Blueprint, render_template, request, session, Response
import things.store as store

login_bp = Blueprint('login', __name__, template_folder='templates', static_folder='static')


@login_bp.route('/signup', methods=["POST"])
def signup():
    username = request.form.get('username')
    password = request.form.get('password')
    if not username or not password:
        return render_template('nav_login_result.html', error='Error signing up!')

    try:
        user = store.create_new_user(username, password, username)
    except Exception as e:
        return render_template('nav_login_result.html', error='Error signing up!')

    session['user'] = user.id

    res = Response(render_template('nav_login_result.html', user=user))
    res.headers['HX-Trigger'] = 'loginSuccessful'
    return res


@login_bp.route('/login', methods=["POST"])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    if not username or not password:
        return render_template('nav_login_result.html', error='Error logging in!')

    try:
        user = store.get_user_by_username_password(username, password)
    except Exception as e:
        return render_template('nav_login_result.html', error='Error logging in!')

    if not user:
        return render_template('nav_login_result.html', error='Error logging in!')

    session['user'] = user.id

    res = Response(render_template('nav_login_result.html', user=user))
    res.headers['HX-Trigger'] = 'loginSuccessful'
    return res


@login_bp.route('/logout', methods=["POST"])
def logout():
    if 'user' in session:
        session.pop('user')

    res = Response(render_template('nav_login_result.html', user=None))
    res.headers['HX-Trigger'] = 'logoutSuccessful'
    return res

