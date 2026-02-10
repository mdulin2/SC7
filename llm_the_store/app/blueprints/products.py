from flask import Blueprint, redirect, render_template, request, session
import things.store as store

products_bp = Blueprint('products', __name__, template_folder='templates', static_folder='static')


@products_bp.route('/products/<product_id>')
def get_product(product_id):
    user = None
    if 'user' in session:
        user = store.get_user_by_id(session['user'])

    product = store.get_product(product_id)

    if not product:
        return redirect('/')

    chat_history = [
        {
            "role": "assistant",
            "content": f"Hello! How may I assist you today? Do you have any questions about {product.name}?"
        }
    ]

    reviews = [r for r in store.get_product_reviews(product_id, user)]

    return render_template('product.html', product=product, chat_history=chat_history, reviews=reviews, user=user)


@products_bp.route('/products/<product_id>/reviews/add')
def review_product_edit(product_id):
    user = None
    if 'user' in session:
        user = store.get_user_by_id(session['user'])

    product = store.get_product(product_id)
    reviews = [r for r in store.get_product_reviews(product_id, user)]
    adding = user is not None

    return render_template('review_product.html', product=product, reviews=reviews, adding=adding, user=user)


@products_bp.route('/products/<product_id>/reviews', methods=["GET"])
def get_product_reviews(product_id):
    user = None
    if 'user' in session:
        user = store.get_user_by_id(session['user'])

    product = store.get_product(product_id)
    reviews = [r for r in store.get_product_reviews(product_id, user)]

    return render_template('review_product.html', product=product, reviews=reviews, user=user)


@products_bp.route('/products/<product_id>/reviews', methods=["POST"])
def review_product(product_id):
    user = None
    if 'user' in session:
        user = store.get_user_by_id(session['user'])

    product = store.get_product(product_id)
    review_text = request.form.get('review')
    rating = request.form.get('rating')
    store.create_product_review(product_id, user.id, review_text, rating)

    reviews = [r for r in store.get_product_reviews(product_id, user)]

    return render_template('review_product.html', product=product, reviews=reviews, user=user)


@products_bp.route('/products/<product_id>/reviews/<review_id>', methods=["DELETE"])
def delete_review(product_id, review_id):
    user = None
    if 'user' in session:
        user = store.get_user_by_id(session['user'])

    review = store.get_product_review(review_id)
    if review is not None and review.user_id == user.id:
        store.delete_product_review(review_id)

    product = store.get_product(product_id)
    reviews = [r for r in store.get_product_reviews(product_id, user)]

    return render_template('review_product.html', product=product, reviews=reviews, user=user)
