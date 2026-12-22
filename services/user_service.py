from werkzeug.security import generate_password_hash, check_password_hash
from project_shop_db.database.database import db
from project_shop_db.models.user import User
from project_shop_db.models.cart import Cart

def register_user(username, email, password):
    if len(username) < 2:
        raise ValueError('Username must be at least 2 characters')
    if len(password) < 6:
        raise ValueError('Password must be at least 6 characters')

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        raise ValueError('User already exists')

    print(username, email, password)

    user = User(
        username=username,
        email=email,
        password=generate_password_hash(password),
        role='user'
    )

    db.session.add(user)
    db.session.flush()

    cart = Cart(user_id=user.id)
    db.session.add(cart)
    db.session.commit()
    return user

def authenticate_user(email, password):
    user = User.query.filter_by(email=email).first()

    if user is None:
        return None

    if not check_password_hash(user.password, password):
        return None
    return user

def get_user_by_id(user_id):
    return db.session.get(User, user_id)