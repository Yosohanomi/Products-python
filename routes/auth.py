import flask
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from project_shop_db.services.user_service import (
    register_user,
    authenticate_user
)

auth_dp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_dp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        password = request.form.get('password')
        username = request.form.get('username')
        email = request.form.get('email')
        print(username, password, email)

        try:
            register_user(username, email, password)
            flash('Success!', 'success')
            return redirect(url_for('auth.login'))
        except ValueError as e:
            flash(str(e), 'danger')

    return render_template('auth/register.html')

@auth_dp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        if current_user.role == 'admin':
            return redirect(url_for('admin.dashboard'))
        return redirect(url_for('products.index'))
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = authenticate_user(email, password)
        if user is None:
            flash('Invalid email or password')
            return redirect(url_for('auth.login'))
        login_user(user)

        if user.role == 'admin':
            return redirect(url_for('admin.dashboard'))
        return redirect(url_for('profile.profile_page'))
    return render_template('auth/login.html')

@auth_dp.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    flask.flash('Success! Logged out.', 'success')
    return redirect(url_for('auth.login'))