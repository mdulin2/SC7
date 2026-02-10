from flask import session
from functools import wraps
import uuid


def session_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user_id = session.get('user_id')
        if 'user_id' not in session or session.get('user_id') is None:
            user_id = str(uuid.uuid4())
            session['user_id'] = user_id
        return f(*args, user_id=user_id, **kwargs)
    return decorated_function
