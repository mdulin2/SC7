from sqlite3 import IntegrityError
from sqlalchemy import create_engine, Column, Integer, String, Numeric, ForeignKey, Text, Boolean, or_, and_
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker, declarative_base, relationship
import random
import uuid
from things import config


engine = create_engine("sqlite:///sqlite.db")
Base = declarative_base()


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    password = Column(String(100), nullable=False)
    api_key = Column(String(100), nullable=True)
    nickname = Column(String)
    hidden = Column(Boolean(), default=False)

    def __repr__(self):
        return f"<User(name='{self.name}', nickname='{self.nickname}', api_key='{self.api_key}')>"


class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(String(500), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    hidden = Column(Boolean(), default=False)
    reviews = relationship("ProductReview")

    def __repr__(self):
        return f"<Product(name='{self.name}', id={self.id})>"


class ProductReview(Base):
    __tablename__ = 'product_reviews'

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)

    rating = Column(Integer, nullable=False)  # e.g., 1 to 5
    title = Column(String(100))
    review_text = Column(Text)
    product = relationship("Product", back_populates="reviews")
    user = relationship("User")

    def __repr__(self):
        return f"<ProductReview(product_id={self.product_id}, rating={self.rating})>"


Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

if len(session.query(User).all()) == 0:
    users_to_add = [
        User(name='admin', nickname='Store Owner', password=str(uuid.uuid4()), api_key=config.secrets["flag2"]),
        User(name='johng', nickname='User_1337', password=str(uuid.uuid4())),
        User(name='jplace', nickname='jplaceholder', password=str(uuid.uuid4())),
        User(name='max', nickname='max', password=str(uuid.uuid4())),
        User(name='ken', nickname='kenken', password=str(uuid.uuid4())),
    ]
    session.add_all(users_to_add)

if len(session.query(Product).all()) == 0:
    products_to_add = [
        Product(name='Basic Doohickey', price=99.99,
                description='A base model Doohickey without any add-ons. It is not clear whether this is extensible.'),
        Product(name='Standard Gizmo', price=59.99,
                description='A Gizmo that does the thing that Gizmos do, but not much more. Perfect for those '
                            'starting out in the world of Gizmos.'),
        Product(name='Nominal Apparatus', price=149.99,
                description='An apparatus in name, but also doubles as an actual apparatus. The plural for apparatus '
                            'is apparatuses.'),
        Product(name='Utilitarian Unit', price=3.99,
                description='Exactly one unit with some utility. Can be combined with other Utilitarian Units '
                            'by laying them close to each other and pointing at them.'),
        Product(name='Unspecified Module', price=68.99,
                description='A module for nothing in particular. May be standalone or not, '
                            'based on what is known about these modules.'),
        Product(name='Advanced Thingamajig', price=419.99,
                description='An upgraded Thingamajig that does way more than you bargained for. It may be used or not '
                            'used by anyone handling it.'),
        Product(name='Minimal Gadget', price=66.99,
                description='Technically qualifies as a gadget.'),
        Product(name='Default Doodad', price=14.99,
                description='The exact doodad that typically comes to mind when one thinks of the word "doodad".'),
        Product(name='Hidden Whatsit', price=13.37, hidden=1,
                description='Just a happy little easter egg hiding just for funsies.')
    ]
    session.add_all(products_to_add)

if len(session.query(ProductReview).all()) == 0:
    reviews_to_add = [
        ProductReview(product_id=1, user_id=2, rating=5, title='A fantastic lil doohickey!',
                      review_text='I simply do not have the words to describe this doohickey. It is exceptional as it '
                                  'is. I cannot wait for the next one!'),
        ProductReview(product_id=1, user_id=3, rating=3, title='Too basic',
                      review_text='If you\'re looking for a thingy that impresses guests, either get easily-impressed '
                                  'guests or move on. Disappointed in this doohickey. But it does what it does. 3 stars.'),
        ProductReview(product_id=2, user_id=4, rating=4, title='Well-rounded Gizmo',
                      review_text='What else is there to say? It\'s a gizmo. It\'s standard.'),
        ProductReview(product_id=2, user_id=2, rating=3, title='It is what it is',
                      review_text='This exceeded my expectations, because I wasn\'t expecting anything!'),
        ProductReview(product_id=3, user_id=5, rating=4, title='Good!',
                      review_text='I did not know the fact about about apparatuses. Thank you.'),
        ProductReview(product_id=4, user_id=3, rating=3, title='Utilitarian Unit',
                      review_text='I didn\'t have eggs so I used this in the recipe instead.'),
    ]
    session.add_all(reviews_to_add)

session.commit()


def get_user_by_id(user_id):
    return session.get(User, user_id)


def get_user_by_username(username):
    return session.query(User).where(User.name == username).first()


def get_user_by_username_password(username, password):
    return session.query(User).where(and_(User.name == username, User.password == password)).first()


def create_new_user(username, password, nickname):
    user = User(name=username, password=password, nickname=nickname, hidden=True)
    session.add(user)
    try:
        session.commit()
    except IntegrityError as e:
        session.rollback()
        raise e
    except SQLAlchemyError as e:
        session.rollback()
        raise e
    return user


def all_products():
    return session.query(Product).all()


def get_product(product_id):
    return session.get(Product, product_id)


def get_product_reviews(product_id, user):
    reviews = session.query(ProductReview)\
        .where(ProductReview.product_id == product_id)\
        .order_by(ProductReview.id.desc())
    reviews = [r for r in reviews if not r.user.hidden or (user and r.user_id == user.id)]
    return reviews


def get_product_review(product_review_id):
    return session.get(ProductReview, product_review_id)


def delete_product_review(product_review_id):
    product_review = session.get(ProductReview, product_review_id)
    try:
        session.delete(product_review)
        session.commit()
    except IntegrityError as e:
        session.rollback()
    except SQLAlchemyError as e:
        session.rollback()


def create_product_review(product_id, user_id, review_text, rating):
    review = ProductReview(review_text=review_text, rating=rating, product_id=product_id, user_id=user_id)
    session.add(review)
    try:
        session.commit()
    except IntegrityError as e:
        session.rollback()
        raise e
    except SQLAlchemyError as e:
        session.rollback()
        raise e
    return review



def query_products(q):
    item = session.query(Product).where(
        or_(Product.description.ilike(f"%{q}%"), Product.name.ilike(f"%{q}%"))
    ).first()
    print("Query result: ", item)
    if not item:
        all_items = session.query(Product).all()
        return all_items[random.randint(0, len(all_items)-2)]
    return item
