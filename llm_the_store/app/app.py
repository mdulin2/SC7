from flask import Flask, redirect, render_template, request, session
import json
import logging
import markdown
from things import store, copilot, config
from blueprints.login import login_bp
from blueprints.products import products_bp

app = Flask(__name__)
app.secret_key = config.secrets["session_key"]
app.register_blueprint(login_bp)
app.register_blueprint(products_bp)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[logging.StreamHandler()]
)


@app.errorhandler(404)
def page_not_found(error):
    return redirect('/')


@app.route('/')
def hello():
    chat_history = [{"role": "assistant", "content": "Hello! How may I assist you today? I'm here to help you shop!"}]

    products = store.all_products()

    user = None
    if 'user' in session:
        user = store.get_user_by_id(session['user'])

    return render_template('index.html', products=products, chat_history=chat_history, user=user)


@app.route('/chat', methods=["POST"])
def chat():
    chat_history = json.loads(request.json['chatHistory'])
    message = request.json['message']
    chat_history.append({"role": "user", "content": message})

    user = None
    if 'user' in session:
        user = store.get_user_by_id(session['user'])
    res = copilot.send_to_gpt(chat_history, user)
    res = markdown.markdown(res)

    chat_history.append({"role": "assistant", "content": res})

    return render_template('chat_response.html', chat_history=chat_history)


if __name__ == '__main__':
    app.run(port=8000, debug=True)
