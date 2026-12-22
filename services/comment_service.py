from project_shop_db.database.database import db
from project_shop_db.models.comment import Comment
from project_shop_db.models.product import Product


def create_comment(user_id, product_id, text):
    if len(text.strip()) < 1:
        raise ValueError("Text must have at least 1 characters")

    comment = Comment(text=text)
    db.session.add(comment)
    db.session.commit()

    product = Product.query.filter_by(id=product_id).first()

    if product is None:
        raise ValueError("Product not found")

    comment = Comment(user_id=user_id, product_id=product_id, text=text)

    db.session.add(comment)
    db.session.commit()

    return comment
