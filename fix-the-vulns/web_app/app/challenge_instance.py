from flask import current_app
import os
from challenges.loader import challenge_loader
from user_submissions import load_submitted_module


def ensure_submissions_dir(chal_id):
    directory_path = os.path.join(current_app.instance_path, 'submissions', 'challenge'+str(chal_id))

    if not os.path.exists(directory_path):
        os.makedirs(directory_path)

    return directory_path


def delete_submitted_code(user_id, chal_id):
    filename = f"submission_{user_id[-12:]}.py"
    directory_path = ensure_submissions_dir(chal_id)
    filepath = os.path.join(directory_path, filename)

    if os.path.exists(filepath):
        os.remove(filepath)


def get_challenge_instance_code(user_id, chal_id):
    filename = f"submission_{user_id[-12:]}.py"
    directory_path = ensure_submissions_dir(chal_id)
    filepath = os.path.join(directory_path, filename)

    code = challenge_loader.get_unmarked_source(chal_id)

    if not os.path.exists(filepath):
        with open(filepath, 'w') as f:
            f.write(code)
    else:
        with open(filepath, 'r') as f:
            code = f.read()

    return code


def update_challenge_instance_code(user_id, chal_id, code):
    filename = f"submission_{user_id[-12:]}.py"
    directory_path = ensure_submissions_dir(chal_id)
    filepath = os.path.join(directory_path, filename)

    if not os.path.exists(filepath):
        with open(filepath, 'w') as f:
            f.write(code)
        return True
    else:
        with open(filepath, 'r') as f:
            existing_code = f.read()

    if code == existing_code:
        return False

    with open(filepath, 'w') as f:
        f.write(code)
    return True


def run_tests_on_challenge_instance(user_id, chal_id):
    dyn_mod = load_submitted_module(user_id, chal_id)

    test = challenge_loader.tests[chal_id]

    return test.test_challenge(dyn_mod)



