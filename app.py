import os

from flask import Flask
from flask_login import LoginManager

from project_shop_db.database.database import db, create_admin
from project_shop_db.models.user import User
from project_shop_db.models.comment import Comment
from project_shop_db.models.product import Product
from project_shop_db.models.cart import Cart, CartItem
from project_shop_db.routes.auth import auth_dp
from project_shop_db.routes.admin import admin_bp
from project_shop_db.routes.profile import profile_bp

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///shop.db'
app.config['SECRET_KEY'] = "key"
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = os.path.join(app.static_folder, 'uploads')

db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)

login_manager.login_view = 'auth.login'
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.register_blueprint(admin_bp)
app.register_blueprint(auth_dp)
app.register_blueprint(profile_bp)
with app.app_context():
    db.create_all()
    create_admin()

if __name__ == '__main__':
    app.run(debug=True)