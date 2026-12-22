from project_shop_db.database.database import db
from project_shop_db.models.product import Product

def get_product_by_id(product_id):
    return db.session.get(Product, product_id)

def get_all_products():
    return Product.query.all()

def create_product(title, description, price, image):
    if len(title.strip()) < 2:
        raise ValueError("Title must have at least 2 characters")

    if price < 0:
        raise ValueError("Price cannot be negative")

    product = Product(title=title, description=description, price=price, image=image)
    db.session.add(product)
    db.session.commit()

def update_product(product_id, title, description, price, image=None):
    product = get_product_by_id(product_id)

    if product is None:
        raise ValueError("Product not found")

    if len(title.strip()) < 2:
        raise ValueError("Title must have at least 2 characters")
    if price < 0:
        raise ValueError("Price cannot be negative")

    product.title = title
    product.description = description
    product.price = price

    if image:
        product.image = image

    db.session.commit()
    return product

def delete_product(product_id):
    product = get_product_by_id(product_id)

    if product is None:
        raise ValueError("Product not found")
    product.is_active = False
    db.session.commit()
    return product

def get_active_products():
    return Product.query.filter(Product.is_active.is_(True)).all()
