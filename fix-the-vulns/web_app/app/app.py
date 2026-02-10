from flask import Flask, render_template, make_response, request, session, redirect, url_for
from sessions import session_required
import challenge_instance
import code_checker
from models import ChallengeTestResults, Editor
from challenges.loader import challenge_loader

app = Flask(__name__)
app.secret_key = 'a_very_secret_key'
app.url_map.strict_slashes = False

for bp in challenge_loader.blueprints:
    app.register_blueprint(bp.bp)


def get_challenges():
    challenges = [v for _, v in challenge_loader.get_challenges().items()]
    for c in challenges:
        if f"challenge{c.chal_id}" in session:
            c.solved = True
    return challenges

@app.route("/")
@session_required
def home(user_id):
    return redirect(url_for('chal_get', chal_id=1))


@app.route("/challenges/<chal_id>/")
@session_required
def chal_get(user_id, chal_id):
    chal_id = int(chal_id)

    code = challenge_instance.get_challenge_instance_code(user_id, chal_id)
    edit_range = challenge_loader.get_editable_range(chal_id)
    editor = Editor(code=code, begin_edit=edit_range[0], end_edit=edit_range[1])

    challenges = get_challenges()
    challenge = challenges[chal_id-1]

    return render_template('index.html', challenges=challenges, challenge=challenge, editor=editor)


@app.route('/challenges/<chal_id>/view')
@session_required
def chal_view(user_id, chal_id):
    chal_id = int(chal_id)
    challenge = get_challenges()[chal_id-1]

    return render_template('challenge_view.html', challenge=challenge)


@app.route('/challenges/<chal_id>/run', methods=['POST'], strict_slashes=False)
@session_required
def handle_upload_and_run(user_id, chal_id):
    chal_id = int(chal_id)
    code = request.form.get('code')
    extracted_snippet, _, _ = code_checker.compare_submission_with_original_and_extract(chal_id, code)

    error = code_checker.validate_submitted_snippet(extracted_snippet)
    if error:
        res = make_response(render_template('error.html', title='Rejected!', message=error))
        return res

    challenge_instance.update_challenge_instance_code(user_id, chal_id, code)
    message = "Your code has been uploaded!"

    try:
        tests = challenge_instance.run_tests_on_challenge_instance(user_id, chal_id)
    except Exception as ex:
        print(ex)
        message = "Check your code for syntax errors."
        return render_template('error.html', title='Rejected!', message=message)

    passes = len([True for test in tests if not test.passes]) == 0
    results = ChallengeTestResults(tests=tests, passes=passes)

    first_pass = False
    if passes and (f"challenge{chal_id}" not in session or not session.get(f"challenge{chal_id}")):
        session[f"challenge{chal_id}"] = True
        first_pass = True
        message = "Congratulations! You've completed the challenge!"

    challenges = get_challenges()
    challenge = challenges[chal_id-1]

    res = make_response(render_template('challenge_tests.html', results=results, challenge=challenge,
                                        challenges=challenges, message=message))
    if first_pass:
        res.headers['HX-Trigger'] = 'challengePassed'

    return res

@app.route('/challenges/<chal_id>/editor')
@session_required
def get_editor(user_id, chal_id):
    chal_id = int(chal_id)

    code = challenge_instance.get_challenge_instance_code(user_id, chal_id)
    edit_range = challenge_loader.get_editable_range(chal_id)
    editor = Editor(code=code, begin_edit=edit_range[0], end_edit=edit_range[1])

    return render_template('codemirror.html', editor=editor)


@app.route('/challenges/<chal_id>/', methods=['DELETE'])
@session_required
def handle_delete(user_id, chal_id):
    chal_id = int(chal_id)
    challenge_instance.delete_submitted_code(user_id, chal_id)

    challenges = get_challenges()
    challenge = challenges[chal_id-1]

    return render_template('delete.html', challenge=challenge)


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, port=8000)
