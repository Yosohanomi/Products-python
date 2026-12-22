from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import current_user, login_required

from project_shop_db.services.file_service import save_product_image
from project_shop_db.services.product_service import (
    get_all_products,
    create_product,
    get_product_by_id,
    update_product,
    delete_product,
)

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/')
@login_required
def dashboard():
    if current_user.role != 'admin':
         return redirect(url_for('auth.login'))

    products = get_all_products()
    return render_template('admin/dashboard.html', products=products)

@admin_bp.route('/product/create', methods=['GET', 'POST'])
@login_required
def create_product_route():
    if current_user.role != 'admin':
         return redirect(url_for('auth.login'))

    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        price = request.form['price']
        image = request.files.get('image')

        print(title, description, price, image)

        try:
            saved_image = save_product_image(image)
            create_product(
                title=title,
                description=description,
                price=float(price),
                image=saved_image,
            )

            flash('Product successfully created!', 'success')
            return redirect(url_for('admin.dashboard'))
        except (ValueError, TypeError) as e:
            flash(str(e), 'danger')

    return render_template('admin/create_product_route.html')

@admin_bp.route('/product/<int:product_id>', methods=['GET', 'POST'])
@login_required
def edit_product_route(product_id):
    product = get_product_by_id(product_id=product_id)
    if product is None:
        flash('Product not found!', 'danger')
        return redirect(url_for('admin.dashboard'))

    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        price = request.form.get('price')
        image_file = request.files.get('image')

        try:
            image = None
            if image_file and image_file.filename:
                image = save_product_image(image_file)
            update_product(
                product_id=product_id,
                title=title,
                description=description,
                price=float(price),
                image=image
            )

            flash('Product successfully updated!', 'success')
            return redirect(url_for('admin.dashboard'))
        except (ValueError, TypeError) as e:
            flash(str(e), 'danger')

    return render_template('admin/edit_product_route.html', product=product)

@admin_bp.route('/product/<int:product_id>/delete', methods=['POST'])
@login_required
def delete_product_route(product_id):
    if current_user.role != 'admin':
        return redirect(url_for('auth.login'))

    product = get_product_by_id(product_id=product_id)
    if product is None:
        flash('Product not found!', 'danger')
        return redirect(url_for('admin.dashboard'))

    try:
        delete_product(product_id=product_id)
        flash('Product successfully deleted!', 'success')
    except (ValueError, TypeError) as e:
        flash(str(e), 'danger')

    return redirect(url_for('admin.dashboard'))
