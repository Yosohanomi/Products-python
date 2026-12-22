from project_shop_db.database.database import db
from project_shop_db.models.cart import Cart, CartItem
from project_shop_db.models.product import Product

def add_to_cart(user_id, product_id):
    cart = Cart.query.filter_by(user_id=user_id).first()

    if cart is None:
        raise ValueError('Cart not found')

    product = db.session.get(Product, product_id)
    if product is None:
        raise ValueError('Product not found')

    item = CartItem.query.filter_by(cart_id=cart.id, product_id=product_id).first()

    if item:
        item.quantity += 1
    else:
        item = CartItem(cart_id=cart.id, product_id=product.id, quantity=1)
        db.session.add(item)
    db.session.commit()
    return item

def get_user_cart(user_id):
    return Cart.query.filter_by(user_id=user_id).first()

def remove_from_cart(user_id, product_id):
    cart = Cart.query.filter_by(user_id=user_id).first()
    if cart is None:
        raise ValueError('Cart not found')
    item = CartItem.query.filter_by(cart_id=cart.id, product_id=product_id).first()

    if item is None:
        raise ValueError('Item not found')

    db.session.delete(item)
    db.session.commit()
    return item

def get_cart_total(user_id):
    cart = get_user_cart(user_id)
    if cart is None:
        return 0

    return sum(
        item.product.price * item.quantity
        for item in cart.items
    )

def get_cart_items_count(user_id):
    cart = get_user_cart(user_id)
    if cart is None:
        return 0
    return sum(item.quantity for item in cart.items)
