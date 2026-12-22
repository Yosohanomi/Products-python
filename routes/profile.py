import flask
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user
from project_shop_db.services.cart_service import (
    add_to_cart,
    remove_from_cart,
    get_user_cart,
    get_cart_total,
    get_cart_items_count
)
from project_shop_db.services.product_service import get_active_products

profile_bp = Blueprint('profile', __name__)
# , url_prefix='/profile'

@profile_bp.route('/')
@login_required
def profile_page():
    products = get_active_products()
    cart_count = 0
    if current_user.is_authenticated:
        cart_count = get_cart_items_count(current_user.id)
    return render_template('/profile/profile.html', user=current_user, products=products)

@profile_bp.route('/cart')
@login_required
def cart_page():
    items = get_user_cart(current_user.id)
    total = get_cart_total(current_user.id)

    return render_template('cart/cart.html', cart=items, total=total)

@profile_bp.route('/cart/add/<int:product_id>', methods=['POST'])
@login_required
def cart_add_product(product_id):
    try:
        add_to_cart(current_user.id, product_id)
        flash('You have successfully added to the cart', "success")

    except ValueError as e:
        flash(str(e), "danger")
    return redirect(url_for('profile.profile_page'))

@profile_bp.route('/cart/remove/<int:product_id>', methods=['POST'])
@login_required
def cart_remove_product(product_id):
    try:
        remove_from_cart(current_user.id, product_id)
        flash('You have successfully removed from the cart', "success")
    except ValueError as e:
        flash(str(e), "danger")
    return redirect(url_for('profile.cart_page'))


