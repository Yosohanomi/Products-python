from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

db = SQLAlchemy()


def create_admin():

    from project_shop_db.models.user import User

    admin = User.query.filter_by(email='admin@shop.com').first()

    if admin is None:
        admin = User(
            username='admin',
            email='admin@shop.com',
            password=generate_password_hash('Admin12345'),
            role='admin'
        )

        db.session.add(admin)
        db.session.commit()

        print('Admin created successfully!')
    else:
        print('Admin already exists!')
