from project_shop_db.database.database import db
from flask_login import UserMixin
from sqlalchemy.orm import relationship

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    password = db.Column(db.String(100), nullable=False)

    role = db.Column(db.String(20), default='user') #admin/user

    comments = relationship('Comment', back_populates='user')

    cart = relationship('Cart', back_populates='user', uselist=False)

    def __repr__(self):
        return f'<User> {self.username}'